/**
 * Dashboard JavaScript
 * Student Records Management
 */

document.addEventListener('DOMContentLoaded', function () {
    const searchInput = document.getElementById('searchInput');
    const studentsTable = document.getElementById('studentsTable');
    let allStudents = [];

    // Store original data
    loadStudentData();

    // Search functionality
    if (searchInput) {
        searchInput.addEventListener('input', function () {
            const searchTerm = this.value.toLowerCase().trim();
            filterTable(searchTerm);
        });
    }

    // Event delegation for delete buttons
    if (studentsTable) {
        studentsTable.addEventListener('click', function (e) {
            const deleteBtn = e.target.closest('.delete-btn');
            if (deleteBtn) {
                const studentId = deleteBtn.getAttribute('data-student-id');
                const studentName = deleteBtn.getAttribute('data-student-name');
                deleteStudent(studentId, studentName);
            }
        });
    }
});

function loadStudentData() {
    // Get all table rows and store them
    const tbody = document.querySelector('#studentsTable tbody');
    if (tbody) {
        allStudents = Array.from(tbody.querySelectorAll('tr'));
    }
}

function filterTable(searchTerm) {
    const tbody = document.querySelector('#studentsTable tbody');

    if (!searchTerm) {
        // Show all rows
        tbody.innerHTML = '';
        allStudents.forEach(row => tbody.appendChild(row));
        return;
    }

    // Filter rows
    const filteredRows = allStudents.filter(row => {
        const text = row.textContent.toLowerCase();
        return text.includes(searchTerm);
    });

    // Update table
    tbody.innerHTML = '';
    if (filteredRows.length > 0) {
        filteredRows.forEach(row => tbody.appendChild(row));
    } else {
        tbody.innerHTML = '<tr><td colspan="12" class="no-data">No matching records found</td></tr>';
    }
}

function refreshData() {
    location.reload();
}

function filterByBranch() {
    const branchFilter = document.getElementById('branchFilter').value;
    const url = new URL(window.location.href);

    if (branchFilter) {
        url.searchParams.set('branch', branchFilter);
    } else {
        url.searchParams.delete('branch');
    }

    window.location.href = url.toString();
}

async function deleteStudent(studentId, studentName) {
    // Confirm deletion
    if (!confirm(`Are you sure you want to delete the record for ${studentName}?\n\nThis action cannot be undone.`)) {
        return;
    }

    try {
        const response = await fetch(`/api/delete-student/${studentId}`, {
            method: 'DELETE',
            headers: {
                'Content-Type': 'application/json',
            }
        });

        const result = await response.json();

        if (result.success) {
            // Remove the row from table immediately (faster than page reload)
            const row = document.querySelector(`[data-student-id="${studentId}"]`).closest('tr');
            if (row) {
                row.remove();
            }

            // Update student count
            const totalCount = document.querySelector('.stat-badge strong');
            if (totalCount) {
                const currentCount = parseInt(totalCount.textContent);
                totalCount.textContent = currentCount - 1;
            }

            // Show success message
            alert('Student record deleted successfully!');

            // Refresh data in background to keep everything in sync
            loadStudentData();
        } else {
            alert(`Error: ${result.error || 'Failed to delete record'}`);
        }
    } catch (error) {
        alert(`Network error: ${error.message}`);
    }
}

function exportToExcel() {
    // Get table data
    const table = document.getElementById('studentsTable');
    const rows = table.querySelectorAll('tbody tr');

    // Check if there's data
    if (rows.length === 0 || rows[0].querySelector('.no-data')) {
        alert('No data to export');
        return;
    }

    // Create Excel XML content
    let excelContent = `<?xml version="1.0"?>
<?mso-application progid="Excel.Sheet"?>
<Workbook xmlns="urn:schemas-microsoft-com:office:spreadsheet"
 xmlns:o="urn:schemas-microsoft-com:office:office"
 xmlns:x="urn:schemas-microsoft-com:office:excel"
 xmlns:ss="urn:schemas-microsoft-com:office:spreadsheet"
 xmlns:html="http://www.w3.org/TR/REC-html40">
 <Worksheet ss:Name="Student Records">
  <Table>
   <Row>
    <Cell><Data ss:Type="String">Sr. No.</Data></Cell>
    <Cell><Data ss:Type="String">PRN Number</Data></Cell>
    <Cell><Data ss:Type="String">ABC ID</Data></Cell>
    <Cell><Data ss:Type="String">Student Name</Data></Cell>
    <Cell><Data ss:Type="String">Mother Name</Data></Cell>
    <Cell><Data ss:Type="String">Branch</Data></Cell>
    <Cell><Data ss:Type="String">Class</Data></Cell>
    <Cell><Data ss:Type="String">Student Phone</Data></Cell>
    <Cell><Data ss:Type="String">Parent Phone</Data></Cell>
    <Cell><Data ss:Type="String">Email</Data></Cell>
    <Cell><Data ss:Type="String">Birthdate</Data></Cell>
    <Cell><Data ss:Type="String">Created At</Data></Cell>
   </Row>`;

    // Add data rows
    rows.forEach((row, index) => {
        if (!row.querySelector('.no-data')) {
            const cells = row.querySelectorAll('td');
            excelContent += `
   <Row>
    <Cell><Data ss:Type="Number">${index + 1}</Data></Cell>
    <Cell><Data ss:Type="String">${cells[1].textContent.trim()}</Data></Cell>
    <Cell><Data ss:Type="String">${cells[2].textContent.trim()}</Data></Cell>
    <Cell><Data ss:Type="String">${cells[3].textContent.trim()}</Data></Cell>
    <Cell><Data ss:Type="String">${cells[4].textContent.trim()}</Data></Cell>
    <Cell><Data ss:Type="String">${cells[5].textContent.trim()}</Data></Cell>
    <Cell><Data ss:Type="String">${cells[6].textContent.trim()}</Data></Cell>
    <Cell><Data ss:Type="String">${cells[7].textContent.trim()}</Data></Cell>
    <Cell><Data ss:Type="String">${cells[8].textContent.trim()}</Data></Cell>
    <Cell><Data ss:Type="String">${cells[9].textContent.trim()}</Data></Cell>
    <Cell><Data ss:Type="String">${cells[10].textContent.trim()}</Data></Cell>
    <Cell><Data ss:Type="String">${cells[11].textContent.trim()}</Data></Cell>
   </Row>`;
        }
    });

    excelContent += `
  </Table>
 </Worksheet>
</Workbook>`;

    // Create download link with Excel format
    const blob = new Blob([excelContent], { type: 'application/vnd.ms-excel' });
    const link = document.createElement('a');
    const url = URL.createObjectURL(blob);

    link.setAttribute('href', url);
    link.setAttribute('download', `SBGI_Students_${new Date().toISOString().split('T')[0]}.xls`);
    link.style.visibility = 'hidden';

    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);

    // Show success message
    alert('Excel file downloaded successfully!');
}

// Make functions available globally
window.refreshData = refreshData;
window.exportToExcel = exportToExcel;
window.filterByBranch = filterByBranch;
window.deleteStudent = deleteStudent;

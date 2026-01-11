/**
 * Form Validation and Submission Logic
 * Student Data Entry Form
 */

document.addEventListener('DOMContentLoaded', function () {
    const form = document.getElementById('studentForm');
    const submitBtn = document.getElementById('submitBtn');
    const btnText = submitBtn.querySelector('.btn-text');
    const btnLoader = submitBtn.querySelector('.btn-loader');
    const successMessage = document.getElementById('successMessage');
    const errorMessage = document.getElementById('errorMessage');
    const errorList = document.getElementById('errorList');

    // Set max date for birthdate (must be at least 15 years old)
    const birthdateInput = document.getElementById('birthdate');
    const today = new Date();
    const maxDate = new Date(today.getFullYear() - 15, today.getMonth(), today.getDate());
    // birthdateInput.max = maxDate.toISOString().split('T')[0]; // Removed as we're handling dd/mm/yyyy format

    // Real-time validation
    const inputs = form.querySelectorAll('input, select');
    inputs.forEach(input => {
        input.addEventListener('blur', function () {
            validateField(this);
        });

        input.addEventListener('input', function () {
            // Auto-capitalize student and mother names
            if (this.id === 'student_name' || this.id === 'mother_name') {
                this.value = this.value.toUpperCase();
            } else if (this.id === 'birthdate') {
                let value = this.value.replace(/\D/g, ''); // Remove non-digits
                let formattedValue = '';

                if (value.length > 0) {
                    formattedValue += value.substring(0, 2);
                }
                if (value.length >= 3) {
                    formattedValue += '/' + value.substring(2, 4);
                }
                if (value.length >= 5) {
                    formattedValue += '/' + value.substring(4, 8);
                }
                this.value = formattedValue.substring(0, 10); // Limit to dd/mm/yyyy length
            }

            // Clear error on input
            const errorSpan = document.getElementById(`error_${this.id}`);
            if (errorSpan) {
                errorSpan.textContent = '';
            }
            this.classList.remove('error');
        });
    });

    // Form submission
    form.addEventListener('submit', async function (e) {
        e.preventDefault();

        // Hide previous messages
        successMessage.style.display = 'none';
        errorMessage.style.display = 'none';

        // Validate all fields
        let isValid = true;
        inputs.forEach(input => {
            if (!validateField(input)) {
                isValid = false;
            }
        });

        if (!isValid) {
            return;
        }

        // Collect form data
        const formData = {
            prn_number: document.getElementById('prn_number').value.trim(),
            abc_id: document.getElementById('abc_id').value.trim(),
            student_name: document.getElementById('student_name').value.trim(),
            mother_name: document.getElementById('mother_name').value.trim(),
            branch: document.getElementById('branch').value,
            class: document.getElementById('class').value,
            student_phone: document.getElementById('student_phone').value.trim(),
            parent_phone: document.getElementById('parent_phone').value.trim(),
            email: document.getElementById('email').value.trim(),
            birthdate: document.getElementById('birthdate').value
        };

        // Show loading state
        submitBtn.disabled = true;
        btnText.style.display = 'none';
        btnLoader.style.display = 'inline-block';

        try {
            const response = await fetch('/api/submit-student', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(formData)
            });

            const result = await response.json();

            if (result.success) {
                // Show success message
                successMessage.style.display = 'block';
                successMessage.scrollIntoView({ behavior: 'smooth', block: 'nearest' });

                // Reset form
                form.reset();

                // Hide success message after 5 seconds
                setTimeout(() => {
                    successMessage.style.display = 'none';
                }, 5000);
            } else {
                // Show error messages
                errorList.innerHTML = '';

                // Handle both array of errors and single error
                if (result.errors && Array.isArray(result.errors)) {
                    result.errors.forEach(error => {
                        const li = document.createElement('li');
                        li.textContent = error;
                        errorList.appendChild(li);
                    });
                } else if (result.error) {
                    const li = document.createElement('li');
                    li.textContent = result.error;
                    errorList.appendChild(li);
                }

                errorMessage.style.display = 'block';
                errorMessage.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
            }
        } catch (error) {
            // Show network error
            errorList.innerHTML = '<li>Network error. Please check your connection and try again.</li>';
            errorMessage.style.display = 'block';
            errorMessage.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
        } finally {
            // Reset button state
            submitBtn.disabled = false;
            btnText.style.display = 'inline-block';
            btnLoader.style.display = 'none';
        }
    });

    // Field validation function
    function validateField(field) {
        const errorSpan = document.getElementById(`error_${field.id}`);
        let isValid = true;
        let errorMsg = '';

        // Skip if no error span exists
        if (!errorSpan) return true;

        const value = field.value.trim();

        switch (field.id) {
            case 'prn_number':
                if (!value) {
                    errorMsg = 'PRN Number is required';
                    isValid = false;
                } else if (!/^[A-Za-z0-9]+$/.test(value)) {
                    errorMsg = 'PRN Number must be alphanumeric';
                    isValid = false;
                } else if (value.length < 10 || value.length > 14) {
                    errorMsg = 'PRN Number must be 10-14 characters';
                    isValid = false;
                }
                break;

            case 'abc_id':
                if (!value) {
                    errorMsg = 'ABC ID is required';
                    isValid = false;
                } else if (!/^\d{12}$/.test(value)) {
                    errorMsg = 'ABC ID must be exactly 12 digits';
                    isValid = false;
                }
                break;

            case 'student_name':
            case 'mother_name':
                const fieldName = field.id === 'student_name' ? 'Student Name' : 'Mother Name';
                if (!value) {
                    errorMsg = `${fieldName} is required`;
                    isValid = false;
                } else if (!/^[A-Za-z\s]+$/.test(value)) {
                    errorMsg = `${fieldName} must contain only alphabets and spaces`;
                    isValid = false;
                } else if (value.length < 3 || value.length > 100) {
                    errorMsg = `${fieldName} must be 3-100 characters long`;
                    isValid = false;
                }
                break;

            case 'branch':
            case 'class':
                if (!value) {
                    errorMsg = `Please select a ${field.id}`;
                    isValid = false;
                }
                break;

            case 'student_phone':
            case 'parent_phone':
                const phoneType = field.id === 'student_phone' ? 'Student Phone' : 'Parent Phone';
                if (!value) {
                    errorMsg = `${phoneType} is required`;
                    isValid = false;
                } else if (!/^\d{10}$/.test(value)) {
                    errorMsg = `${phoneType} must be exactly 10 digits`;
                    isValid = false;
                }
                break;

            case 'email':
                if (!value) {
                    errorMsg = 'Email is required';
                    isValid = false;
                } else if (!/^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$/.test(value)) {
                    errorMsg = 'Please enter a valid email address';
                    isValid = false;
                }
                break;

            case 'birthdate':
                if (!value) {
                    errorMsg = 'Birthdate is required';
                    isValid = false;
                } else if (!/^\d{2}\/\d{2}\/\d{4}$/.test(value)) {
                    errorMsg = 'Birthdate must be in dd/mm/yyyy format';
                    isValid = false;
                } else {
                    const parts = value.split('/');
                    const day = parseInt(parts[0], 10);
                    const month = parseInt(parts[1], 10); // 1-indexed month
                    const year = parseInt(parts[2], 10);

                    // Check year range (1900 to current year)
                    const currentYear = new Date().getFullYear();
                    if (year < 1900 || year > currentYear) {
                        errorMsg = `Year must be between 1900 and ${currentYear}`;
                        isValid = false;
                    } else {
                        const birthDate = new Date(year, month - 1, day); // Month is 0-indexed in Date constructor

                        // Check for invalid date (e.g., 31/02/2000)
                        if (isNaN(birthDate.getTime()) || birthDate.getDate() !== day || birthDate.getMonth() !== month - 1 || birthDate.getFullYear() !== year) {
                            errorMsg = 'Invalid birthdate';
                            isValid = false;
                        } else {
                            const today = new Date();
                            const age = today.getFullYear() - birthDate.getFullYear();
                            const monthDiff = today.getMonth() - birthDate.getMonth();
                            const actualAge = monthDiff < 0 || (monthDiff === 0 && today.getDate() < birthDate.getDate()) ? age - 1 : age;

                            if (actualAge < 15) {
                                errorMsg = 'Student must be at least 15 years old';
                                isValid = false;
                            } else if (actualAge > 50) {
                                errorMsg = 'Student cannot be more than 50 years old';
                                isValid = false;
                            }
                        }
                    }
                }
                break;
        }

        // Update UI
        if (errorMsg) {
            errorSpan.textContent = errorMsg;
            field.classList.add('error');
            field.classList.remove('success');
        } else {
            errorSpan.textContent = '';
            field.classList.remove('error');
            if (value) {
                field.classList.add('success');
            }
        }

        return isValid;
    }
});

document.addEventListener("DOMContentLoaded", function () {
    // Automatically dismiss flash messages after a short delay.
    const alerts = document.querySelectorAll(".alert");

    alerts.forEach(function (alert) {
        setTimeout(function () {
            if (window.bootstrap) {
                const instance = bootstrap.Alert.getOrCreateInstance(alert);
                instance.close();
            }
        }, 5000);
    });

    // Display the selected PDF filename in the upload form.
    const fileInput = document.querySelector('input[name="resume_file"]');

    if (fileInput) {
        fileInput.addEventListener("change", function () {
            if (this.files.length > 0) {
                const file = this.files[0];

                if (!file.name.toLowerCase().endsWith(".pdf")) {
                    alert("Please select a PDF file.");
                    this.value = "";
                } else if (file.size > 5 * 1024 * 1024) {
                    alert("The maximum file size is 5 MB.");
                    this.value = "";
                }
            }
        });
    }
});
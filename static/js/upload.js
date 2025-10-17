// File upload handling
async function handleFileUpload(event) {
    const file = event.target.files[0];
    if (!file) return;
    
    const statusDiv = document.getElementById('uploadStatus');
    statusDiv.innerHTML = '<span class="upload-loading">📤 Uploading...</span>';
    
    const formData = new FormData();
    formData.append('file', file);
    
    try {
        const response = await fetch('/upload', {
            method: 'POST',
            body: formData
        });
        
        const result = await response.json();
        
        if (result.success) {
            statusDiv.innerHTML = `<span class="upload-success">✓ ${result.message}</span>`;
            
            // Show success notification
            if (window.DashboardUtils) {
                window.DashboardUtils.showMessage(result.message, 'success');
            }
            
            // Reload the page after a short delay
            setTimeout(() => {
                window.location.reload();
            }, 1500);
        } else {
            statusDiv.innerHTML = `<span class="upload-error">✗ ${result.message}</span>`;
            if (window.DashboardUtils) {
                window.DashboardUtils.showMessage(result.message, 'error');
            }
        }
    } catch (error) {
        statusDiv.innerHTML = '<span class="upload-error">✗ Upload failed</span>';
        console.error('Upload error:', error);
        if (window.DashboardUtils) {
            window.DashboardUtils.showMessage('Upload failed. Please try again.', 'error');
        }
    }
    
    // Clear the file input
    event.target.value = '';
    
    // Clear status message after 8 seconds
    setTimeout(() => {
        statusDiv.innerHTML = '';
    }, 8000);
}


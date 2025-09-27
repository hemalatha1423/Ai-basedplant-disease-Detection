let selectedFiles = [];

// Handle image selection
document.getElementById('imageUpload').addEventListener('change', function(event) {
    selectedFiles = event.target.files; // Store selected files in array
    displayImagePreview();
});

// Display selected images in a preview container
function displayImagePreview() {
    const previewContainer = document.getElementById('imagePreview');
    previewContainer.innerHTML = ''; // Clear previous previews

    // Display previews of selected images
    if (selectedFiles.length === 0) {
        previewContainer.innerHTML = "<p>No images selected.</p>"; // If no images are selected
    }

    for (let i = 0; i < selectedFiles.length; i++) {
        const img = document.createElement('img');
        img.src = URL.createObjectURL(selectedFiles[i]);
        img.classList.add('preview-image');

        // Create remove button for each image
        const removeButton = document.createElement('button');
        removeButton.innerText = 'Remove';
        removeButton.classList.add('remove-img-btn');
        removeButton.onclick = function() { removeImage(i); };

        // Append image and remove button to the container
        const imageWrapper = document.createElement('div');
        imageWrapper.classList.add('image-wrapper');
        imageWrapper.appendChild(img);
        imageWrapper.appendChild(removeButton);
        previewContainer.appendChild(imageWrapper);
    }
}

// Upload images to the server
function uploadImages() {
    if (selectedFiles.length === 0) {
        alert('Please select images first.');
        return;
    }

    const formData = new FormData();
    for (let file of selectedFiles) {
        formData.append('images', file);
    }

    fetch('http://127.0.0.1:5000/upload', { // Update to match your Flask backend URL
            method: 'POST',
            body: formData
        })
        .then(response => response.json())
        .then(data => {
            if (data.predictions) {
                displayPredictions(data.predictions);
            } else {
                alert('Error processing images.');
            }
        })
        .catch(error => {
            console.error('Error uploading images:', error);
            alert('Error uploading images!');
        });
}

// Display predictions
function displayPredictions(predictions) {
    const previewContainer = document.getElementById('imagePreview');
    previewContainer.innerHTML = ''; // Clear existing content

    predictions.forEach(prediction => {
        const resultDiv = document.createElement('div');
        resultDiv.classList.add('prediction-result');

        resultDiv.innerHTML = `
            <p><strong>Filename:</strong> ${prediction.filename}</p>
            <p><strong>Class:</strong> ${prediction.class}</p>
            <p><strong>Confidence:</strong> ${(prediction.confidence * 100).toFixed(2)}%</p>
        `;

        previewContainer.appendChild(resultDiv);
    });

    alert('Predictions displayed successfully!');
}


// Remove a specific image by index
function removeImage(index) {
    // Remove image from selected files array
    selectedFiles = Array.from(selectedFiles).filter((_, i) => i !== index);
    displayImagePreview(); // Update the preview to reflect changes
    alert('Image removed successfully.');
}

// Remove all images
function removeSelectedImages() {
    if (selectedFiles.length === 0) {
        alert('No images to remove.');
        return;
    }

    // Clear the selected files array and update the preview
    selectedFiles = [];
    document.getElementById('imageUpload').value = ''; // Reset the file input field
    displayImagePreview(); // Update the preview

    alert('All images removed successfully.');
}
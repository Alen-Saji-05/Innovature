import { useState, useRef } from 'react';

/**
 * ProductForm – Add / Edit product with image upload, preview, and progress bar.
 *
 * Key concepts demonstrated:
 *  • FormData handling (building a FormData object from form fields + file)
 *  • Image preview via FileReader / URL.createObjectURL
 *  • Simulated upload progress bar using setInterval
 */
export default function ProductForm({ product, onSave, onClose }) {
  const isEdit = Boolean(product);

  // ── Form state ───────────────────────────────────────────────
  const [name, setName] = useState(product?.name || '');
  const [price, setPrice] = useState(product?.price?.toString() || '');
  const [description, setDescription] = useState(product?.description || '');

  // ── Image state ──────────────────────────────────────────────
  const [imagePreview, setImagePreview] = useState(product?.image || null);
  const [imageFile, setImageFile] = useState(null);
  const [uploadProgress, setUploadProgress] = useState(0);
  const [isUploading, setIsUploading] = useState(false);
  const [dragOver, setDragOver] = useState(false);

  const fileInputRef = useRef(null);

  // ── Image selection (file input or drag-drop) ────────────────
  const handleFileSelect = (file) => {
    if (!file || !file.type.startsWith('image/')) return;

    setImageFile(file);

    // Create preview via URL.createObjectURL
    const previewUrl = URL.createObjectURL(file);
    setImagePreview(previewUrl);
  };

  const onFileChange = (e) => {
    const file = e.target.files[0];
    handleFileSelect(file);
  };

  const onDrop = (e) => {
    e.preventDefault();
    setDragOver(false);
    const file = e.dataTransfer.files[0];
    handleFileSelect(file);
  };

  const removeImage = () => {
    setImagePreview(null);
    setImageFile(null);
    setUploadProgress(0);
    if (fileInputRef.current) fileInputRef.current.value = '';
  };

  // ── Simulated upload with progress ───────────────────────────
  // In a real app, you'd use XMLHttpRequest or axios with
  // onUploadProgress to track actual upload progress.
  const simulateUpload = () => {
    return new Promise((resolve) => {
      setIsUploading(true);
      setUploadProgress(0);

      let progress = 0;
      const interval = setInterval(() => {
        progress += Math.random() * 25 + 5;
        if (progress >= 100) {
          progress = 100;
          clearInterval(interval);
          setUploadProgress(100);
          setIsUploading(false);
          resolve();
        } else {
          setUploadProgress(Math.round(progress));
        }
      }, 200);
    });
  };

  // ── Form submission ──────────────────────────────────────────
  const handleSubmit = async (e) => {
    e.preventDefault();

    // Build FormData (demonstrates FormData API)
    const formData = new FormData();
    formData.append('name', name.trim());
    formData.append('price', parseFloat(price));
    formData.append('description', description.trim());
    if (imageFile) {
      formData.append('image', imageFile);
    }

    // Log FormData entries for learning purposes
    console.log('── FormData entries ──');
    for (const [key, value] of formData.entries()) {
      console.log(`  ${key}:`, value);
    }

    // Simulate the upload progress
    if (imageFile) {
      await simulateUpload();
    }

    /*
     * In a real application, you would send formData to your API:
     *
     *   const xhr = new XMLHttpRequest();
     *   xhr.upload.onprogress = (e) => {
     *     const percent = Math.round((e.loaded / e.total) * 100);
     *     setUploadProgress(percent);
     *   };
     *   xhr.open('POST', '/api/products');
     *   xhr.send(formData);
     *
     * Or with axios:
     *   await axios.post('/api/products', formData, {
     *     headers: { 'Content-Type': 'multipart/form-data' },
     *     onUploadProgress: (e) => {
     *       setUploadProgress(Math.round((e.loaded * 100) / e.total));
     *     },
     *   });
     */

    // Pass data up to parent
    onSave({
      name: name.trim(),
      price: parseFloat(price),
      description: description.trim(),
      image: imagePreview || product?.image || null,
    });
  };

  const isValid = name.trim() && price && !isNaN(parseFloat(price));

  return (
    <div className="modal-overlay" onClick={onClose}>
      <div className="modal" onClick={(e) => e.stopPropagation()}>
        {/* Header */}
        <div className="modal-header">
          <h2>{isEdit ? '✏️ Edit Product' : '➕ Add Product'}</h2>
          <button className="modal-close" onClick={onClose}>
            ✕
          </button>
        </div>

        {/* Form */}
        <form onSubmit={handleSubmit}>
          <div className="modal-body">
            {/* Name */}
            <div className="form-group">
              <label htmlFor="product-name">Product Name *</label>
              <input
                id="product-name"
                type="text"
                placeholder="e.g. Wireless Mouse"
                value={name}
                onChange={(e) => setName(e.target.value)}
                required
                autoFocus
              />
            </div>

            {/* Price */}
            <div className="form-group">
              <label htmlFor="product-price">Price ($) *</label>
              <input
                id="product-price"
                type="number"
                step="0.01"
                min="0"
                placeholder="0.00"
                value={price}
                onChange={(e) => setPrice(e.target.value)}
                required
              />
            </div>

            {/* Description */}
            <div className="form-group">
              <label htmlFor="product-description">Description</label>
              <textarea
                id="product-description"
                placeholder="Brief product description..."
                value={description}
                onChange={(e) => setDescription(e.target.value)}
                rows={3}
              />
            </div>

            {/* Image Upload */}
            <div className="form-group">
              <label>Product Image</label>

              <div
                className={`upload-zone${dragOver ? ' dragover' : ''}`}
                onClick={() => fileInputRef.current?.click()}
                onDragOver={(e) => {
                  e.preventDefault();
                  setDragOver(true);
                }}
                onDragLeave={() => setDragOver(false)}
                onDrop={onDrop}
              >
                <input
                  ref={fileInputRef}
                  type="file"
                  accept="image/*"
                  onChange={onFileChange}
                />
                <div className="upload-icon">☁️</div>
                <p className="upload-zone-text">
                  Drag & drop an image or <span>browse</span>
                </p>
              </div>

              {/* Image Preview */}
              {imagePreview && (
                <div className="image-preview">
                  <img src={imagePreview} alt="Preview" />
                  <button
                    type="button"
                    className="remove-preview"
                    onClick={removeImage}
                    title="Remove image"
                  >
                    ✕
                  </button>
                </div>
              )}

              {/* Upload Progress Bar */}
              {isUploading && (
                <div className="progress-container">
                  <div className="progress-label">
                    <span>Uploading...</span>
                    <span>{uploadProgress}%</span>
                  </div>
                  <div className="progress-bar-track">
                    <div
                      className={`progress-bar-fill${uploadProgress === 100 ? ' complete' : ''}`}
                      style={{ width: `${uploadProgress}%` }}
                    />
                  </div>
                </div>
              )}
            </div>
          </div>

          {/* Footer */}
          <div className="modal-footer">
            <button type="button" className="btn btn-secondary" onClick={onClose}>
              Cancel
            </button>
            <button
              type="submit"
              className="btn btn-primary"
              disabled={!isValid || isUploading}
              id="btn-save-product"
            >
              {isUploading ? 'Uploading...' : isEdit ? 'Save Changes' : 'Add Product'}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}

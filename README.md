# Week 19 – Admin Dashboard with Image Uploads

A React admin dashboard for managing products with full CRUD operations, image uploads with progress tracking, and client-side image previews.

## Features

- **Product CRUD** – Add, edit, and delete products through modal forms
- **Image Upload with Progress Bar** – Simulated upload progress with animated bar (includes comments for real API integration)
- **Image Preview** – Instant client-side preview using `URL.createObjectURL()` before uploading
- **Drag & Drop** – Drop images directly onto the upload zone
- **FormData Handling** – Builds `FormData` objects with file + text fields, logged to console on submit
- **Toast Notifications** – Success/error feedback on every action

## Tech Stack

- React 19 + Vite
- Vanilla CSS (dark theme)

## Getting Started

```bash
npm install
npm run dev
```

Open [http://localhost:5173](http://localhost:5173) in your browser.

## Project Structure

```
src/
├── components/
│   ├── ProductForm.jsx      # Add/Edit form with image upload & progress bar
│   ├── ProductTable.jsx     # Product listing table with actions
│   ├── DeleteConfirm.jsx    # Delete confirmation modal
│   └── Toast.jsx            # Notification component
├── App.jsx                  # Main app – state management & CRUD logic
├── index.css                # Design system & all styles
└── main.jsx                 # Entry point
```

## Key Concepts

### FormData Handling

`ProductForm.jsx` demonstrates building a `FormData` object from form fields and a file input:

```js
const formData = new FormData();
formData.append('name', name);
formData.append('price', parseFloat(price));
formData.append('description', description);
if (imageFile) {
  formData.append('image', imageFile);
}
```

### Upload Progress Tracking

The progress bar is simulated in this demo. For a real API, you would use:

**XMLHttpRequest:**

```js
const xhr = new XMLHttpRequest();
xhr.upload.onprogress = (e) => {
  const percent = Math.round((e.loaded / e.total) * 100);
  setUploadProgress(percent);
};
xhr.open('POST', '/api/products');
xhr.send(formData);
```

**Axios:**

```js
await axios.post('/api/products', formData, {
  headers: { 'Content-Type': 'multipart/form-data' },
  onUploadProgress: (e) => {
    setUploadProgress(Math.round((e.loaded * 100) / e.total));
  },
});
```

### Image Preview

Files are previewed instantly on the client using the browser's object URL API — no upload required:

```js
const previewUrl = URL.createObjectURL(file);
setImagePreview(previewUrl);
```

## How It Works

1. **Add** – Click "+ Add Product", fill the form, optionally upload an image, and submit
2. **Edit** – Click "Edit" on any product row to modify its details
3. **Delete** – Click "Delete" to open a confirmation dialog before removing
4. **Image Upload** – Select or drag-drop an image to see an instant preview and a progress bar on submit

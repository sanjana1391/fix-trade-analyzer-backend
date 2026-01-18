export default function UploadZip({ onUpload }) {
  const handleUpload = async (e) => {
    const file = e.target.files[0];
    if (!file) return;

    const formData = new FormData();
    formData.append("file", file);

    await fetch("http://127.0.0.1:8001/api/upload", {
      method: "POST",
      body: formData
    });

    onUpload();
  };

  return <input type="file" accept=".zip" onChange={handleUpload} />;
}

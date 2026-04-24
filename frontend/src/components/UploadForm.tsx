import React, { useState } from 'react';
import { useDropzone } from 'react-dropzone';
import api from '../services/api';

interface Props {
  onMatchStart: (matchId: number) => void;
}

const UploadForm: React.FC<Props> = ({ onMatchStart }) => {
  const [resumeId, setResumeId] = useState<number | null>(null);
  const [jobTitle, setJobTitle] = useState('');
  const [jobDesc, setJobDesc] = useState('');
  const [uploadError, setUploadError] = useState<string | null>(null);
  const [matchError, setMatchError] = useState<string | null>(null);

  const onDrop = async (acceptedFiles: File[]) => {
    setUploadError(null);
    const file = acceptedFiles[0];
    const formData = new FormData();
    formData.append('file', file);
    try {
      const res = await api.post('/upload-resume/', formData);
      setResumeId(res.data.resume_id);
    } catch {
      setUploadError('Failed to upload resume. Please try again.');
    }
  };

  const { getRootProps, getInputProps } = useDropzone({ onDrop, accept: { 'application/pdf': ['.pdf'] } });

  const handleCreateJob = async () => {
    setMatchError(null);
    try {
      const formData = new FormData();
      formData.append('title', jobTitle);
      formData.append('description', jobDesc);
      const jobRes = await api.post('/create-job/', formData);
      const jobId = jobRes.data.job_id;
      const matchRes = await api.post('/start-match/', null, { params: { resume_id: resumeId, job_id: jobId } });
      onMatchStart(matchRes.data.match_id);
    } catch {
      setMatchError('Failed to start matching. Please try again.');
    }
  };

  return (
    <div className="space-y-4">
      <div {...getRootProps()} className="border-2 border-dashed p-6 text-center cursor-pointer">
        <input {...getInputProps()} />
        <p>Drag & drop your resume (PDF) here, or click to select</p>
      </div>
      {uploadError && <p className="text-red-600">❌ {uploadError}</p>}
      {resumeId && <p className="text-green-600">✅ Resume uploaded (ID: {resumeId})</p>}
      <input
        type="text"
        placeholder="Job title"
        className="border p-2 w-full"
        value={jobTitle}
        onChange={(e) => setJobTitle(e.target.value)}
      />
      <textarea
        placeholder="Paste job description here..."
        className="border p-2 w-full h-40"
        value={jobDesc}
        onChange={(e) => setJobDesc(e.target.value)}
      />
      {matchError && <p className="text-red-600">❌ {matchError}</p>}
      <button onClick={handleCreateJob} disabled={!resumeId || !jobTitle || !jobDesc} className="bg-blue-600 text-white px-4 py-2 rounded">
        Start Matching
      </button>
    </div>
  );
};

export default UploadForm;

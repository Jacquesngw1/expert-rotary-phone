import React, { useState } from 'react';
import usePolling from '../hooks/usePolling';
import RadarChart from './RadarChart';

interface Props {
  matchId: number;
}

const MatchDashboard: React.FC<Props> = ({ matchId }) => {
  const { data, loading } = usePolling(`/api/match/${matchId}`, 2000);
  const [coverLetter, setCoverLetter] = useState('');

  const generateCoverLetter = async () => {
    // Mock: In real project, call OpenAI or local LLM
    setCoverLetter(`Dear Hiring Manager,\n\nYour resume matches the job at ${(data.similarity * 100).toFixed(1)}%...`);
  };

  if (loading) return <div className="text-center mt-8">⏳ Processing your match... (this may take a few seconds)</div>;
  if (!data) return null;

  const overallScore = data.similarity ?? 0;

  return (
    <div className="mt-8 p-4 border rounded shadow">
      <h2 className="text-2xl">Match Score: {(overallScore * 100).toFixed(1)}%</h2>
      <RadarChart scores={{ skills: overallScore, experience: overallScore, education: overallScore }} />
      <button onClick={generateCoverLetter} className="bg-green-600 text-white px-4 py-2 mt-4 rounded">
        ✍️ Generate Cover Letter
      </button>
      {coverLetter && <pre className="mt-4 p-2 bg-gray-100 rounded whitespace-pre-wrap">{coverLetter}</pre>}
    </div>
  );
};

export default MatchDashboard;

import React, { useState } from 'react';
import UploadForm from './components/UploadForm';
import MatchDashboard from './components/MatchDashboard';

const App: React.FC = () => {
  const [matchId, setMatchId] = useState<number | null>(null);

  return (
    <div className="container mx-auto p-4">
      <h1 className="text-3xl font-bold mb-4">🤖 AI Resume–Job Matcher</h1>
      <UploadForm onMatchStart={setMatchId} />
      {matchId && <MatchDashboard matchId={matchId} />}
    </div>
  );
};

export default App;

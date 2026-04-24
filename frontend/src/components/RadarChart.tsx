import React from 'react';
import { Radar, RadarChart as RechartsRadar, PolarGrid, PolarAngleAxis, PolarRadiusAxis, ResponsiveContainer } from 'recharts';

interface Props {
  scores: { skills: number; experience: number; education: number };
}

const RadarChart: React.FC<Props> = ({ scores }) => {
  const data = [
    { subject: 'Skills', score: scores.skills * 100 },
    { subject: 'Experience', score: scores.experience * 100 },
    { subject: 'Education', score: scores.education * 100 },
  ];
  return (
    <ResponsiveContainer width="100%" height={300}>
      <RechartsRadar outerRadius="80%" data={data}>
        <PolarGrid />
        <PolarAngleAxis dataKey="subject" />
        <PolarRadiusAxis angle={30} domain={[0, 100]} />
        <Radar name="Match" dataKey="score" stroke="#8884d8" fill="#8884d8" fillOpacity={0.6} />
      </RechartsRadar>
    </ResponsiveContainer>
  );
};

export default RadarChart;

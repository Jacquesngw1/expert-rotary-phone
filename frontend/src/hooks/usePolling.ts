import { useState, useEffect } from 'react';
import api from '../services/api';

const usePolling = (url: string, intervalMs: number) => {
  const [data, setData] = useState<any>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    let isMounted = true;
    let timeoutId: ReturnType<typeof setTimeout> | null = null;

    const poll = async () => {
      try {
        const res = await api.get(url);
        if (isMounted) {
          setData(res.data);
          setLoading(false);
          if (res.data.status === 'completed' || res.data.status === 'failed') return; // stop polling
          timeoutId = setTimeout(poll, intervalMs);
        }
      } catch {
        if (isMounted) {
          timeoutId = setTimeout(poll, intervalMs);
        }
      }
    };

    poll();
    return () => {
      isMounted = false;
      if (timeoutId !== null) clearTimeout(timeoutId);
    };
  }, [url, intervalMs]);

  return { data, loading };
};

export default usePolling;

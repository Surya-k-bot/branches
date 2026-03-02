import { useEffect, useState } from 'react';
import apiClient from '../../api/client';
import CreateDonationPage from './CreateDonationPage';

const DonorDashboard = () => {
  const [donations, setDonations] = useState([]);

  useEffect(() => {
    apiClient.get('/donations/').then((res) => setDonations(res.data));
  }, []);

  return (
    <div className="max-w-6xl mx-auto p-6 grid md:grid-cols-2 gap-6">
      <CreateDonationPage />
      <div className="bg-white p-4 rounded shadow">
        <h2 className="text-xl font-semibold mb-3">Donation History</h2>
        {donations.map((d) => <p key={d.id}>#{d.id} - {d.status} - {d.quantity} people</p>)}
      </div>
    </div>
  );
};

export default DonorDashboard;

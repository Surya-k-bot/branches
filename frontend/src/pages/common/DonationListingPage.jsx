import { useEffect, useState } from 'react';
import apiClient from '../../api/client';

const DonationListingPage = () => {
  const [donations, setDonations] = useState([]);

  useEffect(() => {
    apiClient.get('/donations/').then((res) => setDonations(res.data));
  }, []);

  return (
    <div className="max-w-5xl mx-auto p-6">
      <h1 className="text-2xl font-bold mb-4">Donation Listings</h1>
      <div className="grid gap-4">
        {donations.map((d) => (
          <div className="bg-white p-4 rounded shadow" key={d.id}>
            <h2 className="font-semibold">{d.food_type} • Serves {d.quantity}</h2>
            <p>{d.description}</p>
            <p className="text-sm text-slate-500">Status: {d.status}</p>
          </div>
        ))}
      </div>
    </div>
  );
};

export default DonationListingPage;

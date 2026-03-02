import { useEffect, useState } from 'react';
import apiClient from '../../api/client';

const NgoDashboard = () => {
  const [donations, setDonations] = useState([]);
  const [requests, setRequests] = useState([]);

  const loadData = () => {
    apiClient.get('/donations/?radius_km=30').then((res) => setDonations(res.data));
    apiClient.get('/request/my-requests/').then((res) => setRequests(res.data));
  };

  const acceptDonation = async (food) => {
    await apiClient.post('/request/', { food });
    loadData();
  };

  useEffect(loadData, []);

  return (
    <div className="max-w-6xl mx-auto p-6 grid md:grid-cols-2 gap-4">
      <div className="bg-white p-4 rounded shadow">
        <h2 className="text-xl font-semibold mb-2">Nearby Donations</h2>
        {donations.map((d) => (
          <div key={d.id} className="border-b py-2">
            <p>{d.food_type} - {d.quantity} people</p>
            <button onClick={() => acceptDonation(d.id)} className="text-emerald-700">Accept</button>
          </div>
        ))}
      </div>
      <div className="bg-white p-4 rounded shadow">
        <h2 className="text-xl font-semibold mb-2">My Requests</h2>
        {requests.map((r) => <p key={r.id}>Request #{r.id} - {r.status}</p>)}
      </div>
    </div>
  );
};

export default NgoDashboard;

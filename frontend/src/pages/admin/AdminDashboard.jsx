import { useEffect, useState } from 'react';
import apiClient from '../../api/client';

const AdminDashboard = () => {
  const [users, setUsers] = useState([]);
  const [donations, setDonations] = useState([]);

  useEffect(() => {
    apiClient.get('/admin/users/').then((res) => setUsers(res.data));
    apiClient.get('/donations/').then((res) => setDonations(res.data));
  }, []);

  const served = donations.reduce((sum, d) => sum + d.quantity, 0);
  const donors = users.filter((u) => u.role === 'DONOR').length;
  const ngos = users.filter((u) => u.role === 'NGO').length;

  return (
    <div className="max-w-6xl mx-auto p-6 space-y-4">
      <h1 className="text-2xl font-bold">Admin Analytics</h1>
      <div className="grid md:grid-cols-4 gap-3">
        <div className="bg-white p-4 rounded shadow">Total Food Saved: {donations.length}</div>
        <div className="bg-white p-4 rounded shadow">People Served: {served}</div>
        <div className="bg-white p-4 rounded shadow">Active Donors: {donors}</div>
        <div className="bg-white p-4 rounded shadow">Active NGOs: {ngos}</div>
      </div>
    </div>
  );
};

export default AdminDashboard;

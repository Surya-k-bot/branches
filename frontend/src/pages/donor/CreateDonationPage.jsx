import { useState } from 'react';
import apiClient from '../../api/client';

const CreateDonationPage = () => {
  const [form, setForm] = useState({ food_type: 'VEG', quantity: '', cooked_time: '', expiry_time: '', description: '', image_url: '' });
  const [message, setMessage] = useState('');

  const submit = async (e) => {
    e.preventDefault();
    await apiClient.post('/donations/create/', form);
    setMessage('Donation created successfully');
  };

  return (
    <form onSubmit={submit} className="bg-white p-4 rounded shadow space-y-3">
      <h2 className="text-xl font-semibold">Create Donation</h2>
      <select className="border p-2 w-full" value={form.food_type} onChange={(e) => setForm({ ...form, food_type: e.target.value })}>
        <option value="VEG">Veg</option>
        <option value="NON_VEG">Non-Veg</option>
      </select>
      <input className="border p-2 w-full" placeholder="Quantity (people)" onChange={(e) => setForm({ ...form, quantity: e.target.value })} />
      <input className="border p-2 w-full" type="datetime-local" onChange={(e) => setForm({ ...form, cooked_time: e.target.value })} />
      <input className="border p-2 w-full" type="datetime-local" onChange={(e) => setForm({ ...form, expiry_time: e.target.value })} />
      <textarea className="border p-2 w-full" placeholder="Description" onChange={(e) => setForm({ ...form, description: e.target.value })} />
      <input className="border p-2 w-full" placeholder="Image URL" onChange={(e) => setForm({ ...form, image_url: e.target.value })} />
      <button className="bg-emerald-700 text-white px-4 py-2 rounded">Submit</button>
      {message && <p className="text-green-600">{message}</p>}
    </form>
  );
};

export default CreateDonationPage;

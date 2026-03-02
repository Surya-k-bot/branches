import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../../context/AuthContext';

const RegisterPage = () => {
  const [form, setForm] = useState({ name: '', email: '', phone: '', role: 'DONOR', address: '', latitude: '', longitude: '', password: '' });
  const { register } = useAuth();
  const navigate = useNavigate();

  const onChange = (e) => setForm({ ...form, [e.target.name]: e.target.value });

  const submit = async (e) => {
    e.preventDefault();
    await register(form);
    navigate('/login');
  };

  return (
    <form onSubmit={submit} className="max-w-xl mx-auto bg-white p-6 mt-8 rounded shadow grid gap-3">
      <h1 className="text-2xl font-bold">Register</h1>
      {['name', 'email', 'phone', 'address', 'latitude', 'longitude', 'password'].map((field) => (
        <input key={field} name={field} type={field === 'password' ? 'password' : 'text'} placeholder={field} className="border p-2" onChange={onChange} required />
      ))}
      <select name="role" className="border p-2" value={form.role} onChange={onChange}>
        <option value="DONOR">Donor</option>
        <option value="NGO">NGO / Trust / Old Age Home</option>
      </select>
      <button className="bg-emerald-700 text-white p-2 rounded">Create account</button>
    </form>
  );
};

export default RegisterPage;

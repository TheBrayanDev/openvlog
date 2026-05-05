import { useState, useEffect } from 'react';
import { getRecords, createRecord, markPaid, deleteRecord } from './services/api';

const RECORD_TYPES = {
  tax: { label: 'Departamental Tax', value: 'Tax', color: 'bg-blue-500 hover:bg-blue-600' },
  transit: { label: 'Transit Rights', value: 'Transit Rights', color: 'bg-green-500 hover:bg-green-600' },
  soat: { label: 'SOAT', value: 'SOAT', color: 'bg-yellow-500 hover:bg-yellow-600' },
  rtm: { label: 'RTM', value: 'RTM', color: 'bg-purple-500 hover:bg-purple-600' },
  maintenance: { label: 'Maintenance', value: 'Maintenance', color: 'bg-red-500 hover:bg-red-600' }
};

const STATUS_COLORS = {
  'Paid': 'bg-green-100 text-green-800',
  'Pending': 'bg-blue-100 text-blue-800',
  'Due Soon': 'bg-yellow-100 text-yellow-800',
  'Overdue': 'bg-red-100 text-red-800',
  'Completed': 'bg-gray-100 text-gray-800'
};

function App() {
  const [records, setRecords] = useState([]);
  const [filterPlate, setFilterPlate] = useState('');
  const [showForm, setShowForm] = useState(false);
  const [formType, setFormType] = useState('');
  const [loading, setLoading] = useState(false);

  useEffect(() => { loadRecords(); }, []);

  const loadRecords = async () => {
    try {
      const data = await getRecords(filterPlate);
      setRecords(data);
    } catch (error) {
      console.error('Error loading records:', error);
    }
  };

  const handleShowForm = (type) => {
    setFormType(type);
    setShowForm(true);
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);

    const formData = new FormData(e.target);
    const data = Object.fromEntries(formData);

    const payload = {
      plate: data.plate,
      record_type: RECORD_TYPES[formType].value,
    };

    if (formType === 'maintenance') {
      payload.maintenance_details = data.maintenance_details;
      payload.total_cost = parseFloat(data.total_cost);
      payload.performed_date = data.performed_date;
    } else {
      payload.amount = parseFloat(data.amount);
      payload.limit_date = data.limit_date;
      payload.discount_percent = data.discount_percent ? parseFloat(data.discount_percent) : 0;
      payload.discount_limit_date = data.discount_limit_date || null;
    }

    try {
      await createRecord(payload);
      setShowForm(false);
      e.target.reset();
      loadRecords();
    } catch (error) {
      alert('Error: ' + JSON.stringify(error.response?.data || error.message));
    } finally {
      setLoading(false);
    }
  };

  const handleMarkPaid = async (id) => {
    if (!confirm('Mark as paid?')) return;
    await markPaid(id);
    loadRecords();
  };

  const handleDelete = async (id) => {
    if (!confirm('Delete this record?')) return;
    await deleteRecord(id);
    loadRecords();
  };

  return (
    <div className="min-h-screen bg-gray-100">
      <header className="bg-white shadow">
        <div className="max-w-7xl mx-auto py-4 px-4">
          <h1 className="text-3xl font-bold text-gray-900">VLOG - Vehicle Log System</h1>
          <p className="text-gray-600">Keep record of your vehicle logs and payments</p>
        </div>
      </header>

      <main className="max-w-7xl mx-auto py-6 px-4">
        <div className="grid grid-cols-1 lg:grid-cols-4 gap-6">
          {/* Sidebar */}
          <div className="lg:col-span-1">
            <div className="bg-white rounded-lg shadow p-4">
              <h2 className="text-xl font-semibold mb-4">Payment Scheduler</h2>
              <div className="space-y-2">
                {Object.entries(RECORD_TYPES).map(([key, { label, color }]) => (
                  <button
                    key={key}
                    onClick={() => handleShowForm(key)}
                    className={`w-full ${color} text-white py-2 px-4 rounded text-sm`}
                  >
                    {label}
                  </button>
                ))}
              </div>
            </div>
          </div>

          {/* Main Content */}
          <div className="lg:col-span-3">
            {/* Form Modal */}
            {showForm && (
              <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
                <div className="bg-white rounded-lg p-6 max-w-md w-full max-h-[90vh] overflow-y-auto">
                  <h2 className="text-2xl font-semibold mb-4">
                    {RECORD_TYPES[formType]?.label}
                  </h2>
                  <form onSubmit={handleSubmit}>
                    <input type="hidden" name="record_type" value={formType} />

                    <div className="mb-4">
                      <label className="block text-sm font-medium mb-1">Plate</label>
                      <input type="text" name="plate" required
                        className="w-full border rounded px-3 py-2" />
                    </div>

                    {formType !== 'maintenance' && (
                      <>
                        <div className="mb-4">
                          <label className="block text-sm font-medium mb-1">Amount</label>
                          <input type="number" name="amount" step="0.01" required
                            className="w-full border rounded px-3 py-2" />
                        </div>
                        <div className="mb-4">
                          <label className="block text-sm font-medium mb-1">Limit Date (Fecha Límite)</label>
                          <input type="date" name="limit_date" required
                            className="w-full border rounded px-3 py-2"
                            defaultValue={formType === 'tax' ? '2026-06-30' : ''} />
                        </div>
                        <div className="mb-4">
                          <label className="block text-sm font-medium mb-1">Discount % (Optional)</label>
                          <input type="number" name="discount_percent" step="0.01"
                            className="w-full border rounded px-3 py-2" />
                        </div>
                        <div className="mb-4">
                          <label className="block text-sm font-medium mb-1">Discount Valid Until</label>
                          <input type="date" name="discount_limit_date"
                            className="w-full border rounded px-3 py-2" />
                        </div>
                      </>
                    )}

                    {formType === 'maintenance' && (
                      <>
                        <div className="mb-4">
                          <label className="block text-sm font-medium mb-1">Description of Maintenance Done</label>
                          <textarea name="maintenance_details" rows="4" required
                            className="w-full border rounded px-3 py-2"
                            placeholder="e.g., Change of M50B25 head gasket and oil filter"></textarea>
                        </div>
                        <div className="mb-4">
                          <label className="block text-sm font-medium mb-1">Total Cost</label>
                          <input type="number" name="total_cost" step="0.01" required
                            className="w-full border rounded px-3 py-2" />
                        </div>
                        <div className="mb-4">
                          <label className="block text-sm font-medium mb-1">Date Performed</label>
                          <input type="date" name="performed_date" required
                            className="w-full border rounded px-3 py-2" />
                        </div>
                      </>
                    )}

                    <div className="flex space-x-2">
                      <button type="submit" disabled={loading}
                        className="bg-blue-500 hover:bg-blue-600 text-white py-2 px-6 rounded disabled:opacity-50">
                        {loading ? 'Saving...' : 'Save Record'}
                      </button>
                      <button type="button" onClick={() => setShowForm(false)}
                        className="bg-gray-300 hover:bg-gray-400 py-2 px-6 rounded">
                        Cancel
                      </button>
                    </div>
                  </form>
                </div>
              </div>
            )}

            {/* Records List */}
            <div className="bg-white rounded-lg shadow p-6">
              <div className="flex justify-between items-center mb-4">
                <h2 className="text-2xl font-semibold">Records</h2>
                <div className="flex space-x-2">
                  <input type="text" placeholder="Filter by plate"
                    value={filterPlate}
                    onChange={(e) => setFilterPlate(e.target.value)}
                    className="border rounded px-3 py-1" />
                  <button onClick={loadRecords}
                    className="bg-blue-500 text-white px-4 py-1 rounded">
                    Filter
                  </button>
                </div>
              </div>

              <div className="space-y-4">
                {records.length === 0 ? (
                  <p className="text-gray-500">No records found.</p>
                ) : records.map((record) => (
                  <div key={record.id} className="border rounded p-4">
                    <div className="flex justify-between items-start">
                      <div>
                        <h3 className="font-semibold text-lg">{record.plate} - {record.record_type}</h3>
                        <p className="text-sm text-gray-600">Logged: {record.date_logged}</p>
                        {record.amount && (
                          <p className="text-sm">
                            Amount: ${record.amount} | Final: ${record.final_price?.toFixed(2) || record.amount}
                          </p>
                        )}
                        {record.limit_date && (
                          <p className="text-sm">Limit: {record.limit_date}</p>
                        )}
                        {record.maintenance_details && (
                          <p className="text-sm mt-2">{record.maintenance_details}</p>
                        )}
                      </div>
                      <div className="flex items-center space-x-2">
                        <span className={`px-2 py-1 rounded text-xs font-medium ${STATUS_COLORS[record.status] || 'bg-gray-100'}`}>
                          {record.status}
                        </span>
                        {!record.is_paid && (
                          <button onClick={() => handleMarkPaid(record.id)}
                            className="text-xs bg-green-500 text-white px-2 py-1 rounded">
                            Mark Paid
                          </button>
                        )}
                        <button onClick={() => handleDelete(record.id)}
                          className="text-xs bg-red-500 text-white px-2 py-1 rounded">
                          Delete
                        </button>
                      </div>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          </div>
        </div>
      </main>
    </div>
  );
}

export default App;

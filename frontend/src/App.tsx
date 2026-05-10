import React from 'react';
import Dashboard from './components/Dashboard';
import './App.css';

function App() {
  return (
    <div className="App" style={{ padding: '40px', maxWidth: '1200px', margin: '0 auto' }}>
      <header className="App-header" style={{ marginBottom: '40px' }}>
        <h1>StarOfDavid - Investment Analysis</h1>
      </header>
      <main>
        <Dashboard />
      </main>
    </div>
  );
}

export default App;

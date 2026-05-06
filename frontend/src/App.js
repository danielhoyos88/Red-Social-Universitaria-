import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import './App.css';

// TODO: Persona 5 y 6 - Importar componentes cuando estén creados
// import Login from './pages/Login';
// import Register from './pages/Register';
// import Profile from './pages/Profile';
// import Matching from './pages/Matching';
// import Chat from './pages/Chat';

function App() {
  return (
    <Router>
      <div className="App">
        <Routes>
          {/* TODO: Persona 5 - Configurar rutas de autenticación y perfil */}
          <Route path="/" element={<h1>Red Social Universitaria</h1>} />
          {/* <Route path="/login" element={<Login />} /> */}
          {/* <Route path="/register" element={<Register />} /> */}
          {/* <Route path="/profile" element={<Profile />} /> */}
          
          {/* TODO: Persona 6 - Configurar rutas de matching y chat */}
          {/* <Route path="/matching" element={<Matching />} /> */}
          {/* <Route path="/chat/:matchId" element={<Chat />} /> */}
        </Routes>
      </div>
    </Router>
  );
}

export default App;

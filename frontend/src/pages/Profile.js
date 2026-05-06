import React, { useState, useEffect } from 'react';

// TODO: Persona 5 - Implementar componente completo de Profile
// - Mostrar información del usuario
// - Editar perfil
// - Subir foto de perfil
// - Gestionar intereses y hobbies

const Profile = () => {
  const [profile, setProfile] = useState(null);

  useEffect(() => {
    // TODO: Cargar datos del perfil
  }, []);

  return (
    <div className="profile-container">
      <h2>Mi Perfil</h2>
      <p>Componente pendiente de implementación</p>
    </div>
  );
};

export default Profile;

import React, { useState, useEffect } from 'react';

// TODO: Persona 6 - Implementar componente completo de Chat
// - Mostrar mensajes
// - Enviar mensajes
// - WebSocket para tiempo real
// - Indicador de escritura
// - Notificaciones

const Chat = () => {
  const [messages, setMessages] = useState([]);
  const [newMessage, setNewMessage] = useState('');

  useEffect(() => {
    // TODO: Conectar WebSocket
    // TODO: Cargar mensajes históricos
  }, []);

  const handleSendMessage = () => {
    // TODO: Implementar envío de mensaje
    console.log('Envío pendiente');
  };

  return (
    <div className="chat-container">
      <h2>Chat</h2>
      <div className="messages">
        <p>Componente pendiente de implementación</p>
      </div>
      <div className="input-area">
        <input
          type="text"
          value={newMessage}
          onChange={(e) => setNewMessage(e.target.value)}
          placeholder="Escribe un mensaje..."
        />
        <button onClick={handleSendMessage}>Enviar</button>
      </div>
    </div>
  );
};

export default Chat;

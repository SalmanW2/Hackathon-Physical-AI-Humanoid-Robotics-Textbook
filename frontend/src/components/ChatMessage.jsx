import React from 'react';

const ChatMessage = ({ message }) => {
  const { sender, text, citations, isRelevant, isError } = message;

  const messageClass = `chat-message ${sender}-message`;

  return (
    <div className={messageClass}>
      <div className="message-content">
        <p>{text}</p>
        {citations && citations.length > 0 && (
          <div className="citations">
            <small>References:</small>
            <ul>
              {citations.map((citation, index) => (
                <li key={index}>{citation}</li>
              ))}
            </ul>
          </div>
        )}
        {!isRelevant && !isError && (
          <small className="disclaimer">Note: This response may not be directly from textbook content.</small>
        )}
        {isError && (
          <small className="error">Error: Could not process this request.</small>
        )}
      </div>
    </div>
  );
};

export default ChatMessage;
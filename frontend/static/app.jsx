const { useState, useEffect, useRef } = React;

// Import components
const App = () => {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const [sessionId, setSessionId] = useState(null);
  const [userProfile, setUserProfile] = useState(null);
  const [currentState, setCurrentState] = useState('greeting');
  const [loading, setLoading] = useState(false);
  const [suggestedResponses, setSuggestedResponses] = useState([]);
  const messagesEndRef = useRef(null);

  // Scroll to bottom when messages change
  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages]);

  // Initialize with greeting
  useEffect(() => {
    sendInitialMessage();
  }, []);

  const sendInitialMessage = async () => {
    setLoading(true);
    try {
      const response = await fetch('/api/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message: 'Hello' })
      });

      const data = await response.json();
      setSessionId(data.session_id);
      setUserProfile(data.user_profile);
      setCurrentState(data.current_state);
      setSuggestedResponses(data.suggested_responses);

      setMessages([{
        role: 'assistant',
        content: data.assistant_message,
        timestamp: new Date().toISOString()
      }]);
    } catch (error) {
      console.error('Error:', error);
      setMessages([{
        role: 'assistant',
        content: 'Sorry, I encountered an error. Please refresh and try again.',
        timestamp: new Date().toISOString()
      }]);
    }
    setLoading(false);
  };

  const sendMessage = async (text = null) => {
    const messageText = text || input.trim();
    if (!messageText || loading) return;

    // Add user message
    const userMsg = {
      role: 'user',
      content: messageText,
      timestamp: new Date().toISOString()
    };
    setMessages(prev => [...prev, userMsg]);
    setInput('');
    setLoading(true);

    try {
      const response = await fetch('/api/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          message: messageText,
          session_id: sessionId
        })
      });

      const data = await response.json();
      setSessionId(data.session_id);
      setUserProfile(data.user_profile);
      setCurrentState(data.current_state);
      setSuggestedResponses(data.suggested_responses || []);

      // Add assistant message
      const assistantMsg = {
        role: 'assistant',
        content: data.assistant_message,
        timestamp: new Date().toISOString()
      };
      setMessages(prev => [...prev, assistantMsg]);
    } catch (error) {
      console.error('Error:', error);
      setMessages(prev => [...prev, {
        role: 'assistant',
        content: 'Sorry, I encountered an error. Please try again.',
        timestamp: new Date().toISOString()
      }]);
    }
    setLoading(false);
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      sendMessage();
    }
  };

  return (
    <div className="chat-container">
      <Header currentState={currentState} userProfile={userProfile} />
      <div className="messages-container">
        {messages.map((msg, idx) => (
          <MessageBubble key={idx} message={msg} />
        ))}
        {loading && <LoadingIndicator />}
        <div ref={messagesEndRef} />
      </div>
      <div className="input-area">
        <div className="input-wrapper">
          <input
            type="text"
            className="input-field"
            placeholder="Type your message..."
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyPress={handleKeyPress}
            disabled={loading}
          />
          <button
            className="send-button"
            onClick={() => sendMessage()}
            disabled={!input.trim() || loading}
          >
            {loading ? '...' : 'Send'}
          </button>
        </div>
        {suggestedResponses.length > 0 && (
          <div className="quick-replies">
            {suggestedResponses.map((suggestion, idx) => (
              <button
                key={idx}
                className="quick-reply-button"
                onClick={() => sendMessage(suggestion)}
                disabled={loading}
              >
                {suggestion}
              </button>
            ))}
          </div>
        )}
      </div>
    </div>
  );
};

const Header = ({ currentState, userProfile }) => {
  const stateLabels = {
    greeting: 'Welcome',
    assess_goal: 'Assessing Goals',
    assess_level: 'Assessing Level',
    assess_equipment: 'Equipment Check',
    generate_plan: 'Generating Plan',
    nutrition_tips: 'Nutrition Guidance',
    exercise_qa: 'Exercise Details',
    follow_up: 'Ready to Train'
  };

  return (
    <div className="header">
      <h1>💪 Sprync AI Fitness Coach</h1>
      <p>{stateLabels[currentState] || 'Coaching Session'}</p>
    </div>
  );
};

const MessageBubble = ({ message }) => {
  const isUser = message.role === 'user';
  const content = formatMessageContent(message.content);

  return (
    <div className={`message-bubble ${isUser ? 'user' : ''}`}>
      <div className={`message-content ${isUser ? 'user' : 'assistant'}`}>
        {content}
      </div>
    </div>
  );
};

const formatMessageContent = (content) => {
  // Check if content contains workout plan data
  if (content.includes('Weekly') || content.includes('exercises')) {
    return (
      <div>
        {content.split('\n').map((line, idx) => {
          if (line.includes('•')) {
            return <div key={idx} style={{ marginLeft: '10px', marginBottom: '4px' }}>{line}</div>;
          }
          return <div key={idx}>{line}</div>;
        })}
      </div>
    );
  }

  // Regular text content
  return (
    <div>
      {content.split('\n').map((line, idx) => (
        line.trim() ? <div key={idx}>{line}</div> : <div key={idx}><br /></div>
      ))}
    </div>
  );
};

const LoadingIndicator = () => (
  <div className="message-bubble">
    <div className="message-content assistant">
      <div className="typing-indicator">
        <div className="typing-dot"></div>
        <div className="typing-dot"></div>
        <div className="typing-dot"></div>
      </div>
    </div>
  </div>
);

// Render app
ReactDOM.render(<App />, document.getElementById('root'));

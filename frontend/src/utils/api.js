import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_BASE_URL || '/api/chatbot';

class ChatbotAPI {
  static async queryChatbot(queryText, userSessionId = null) {
    try {
      const response = await axios.post(`${API_BASE_URL}/query`, {
        query_text: queryText,
        user_session_id: userSessionId
      });

      return response.data;
    } catch (error) {
      console.error('Error querying chatbot:', error);
      throw error;
    }
  }

  static async healthCheck() {
    try {
      const response = await axios.get('/health');
      return response.data;
    } catch (error) {
      console.error('Health check failed:', error);
      return null;
    }
  }
}

export default ChatbotAPI;
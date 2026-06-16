document.addEventListener('DOMContentLoaded', () => {
    const chatWindow = document.getElementById('chat-window');
    const userInput = document.getElementById('user-input');
    const sendBtn = document.getElementById('send-btn');
    const voiceBtn = document.getElementById('voice-btn');
    const statusText = document.getElementById('status-text');

    // --- Core Chat Functionality ---
    const appendMessage = (text, sender) => {
        const messageDiv = document.createElement('div');
        messageDiv.classList.add('message', ${sender}-message);
        messageDiv.textContent = text;
        chatWindow.appendChild(messageDiv);
        chatWindow.scrollTop = chatWindow.scrollHeight; // Auto-scroll to bottom
    };

    const sendMessage = async () => {
        const query = userInput.value.trim();
        if (query === "") return;

        appendMessage(query, 'user');
        userInput.value = ''; // Clear input

        statusText.textContent = 'Thinking...';
        
        try {
            const response = await fetch('/api/chat', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ query: query })
            });

            const data = await response.json();
            
            // Append bot response
            appendMessage(data.response, 'bot');
            
            // Optional: Text-to-Speech for the bot's response
            if ('speechSynthesis' in window) {
                const utterance = new SpeechSynthesisUtterance(data.response);
                window.speechSynthesis.speak(utterance);
            }

        } catch (error) {
            console.error('Error fetching chat response:', error);
            appendMessage("Sorry, I'm having trouble connecting right now.", 'bot');
        } finally {
            statusText.textContent = '';
        }
    };

    sendBtn.addEventListener('click', sendMessage);
    userInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            sendMessage();
        }
    });


    // --- Voice Input (Web Speech API) ---
    if ('webkitSpeechRecognition' in window || 'SpeechRecognition' in window) {
        const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
        const recognition = new SpeechRecognition();

        recognition.continuous = false;
        recognition.lang = 'en-US'; 
        recognition.interimResults = false; 
        recognition.maxAlternatives = 1;

        voiceBtn.addEventListener('click', () => {
            statusText.textContent = 'Listening... Speak now.';
            recognition.start();
        });

        recognition.onresult = (event) => {
            const transcript = event.results[0][0].transcript;
            userInput.value = transcript;
            statusText.textContent = 'Transcript ready.';
            // Automatically send the transcribed text
            sendMessage();
        };

        recognition.onerror = (event) => {
            statusText.textContent = Voice error: ${event.error};
            console.error(event.error);
        };

        recognition.onend = () => {
            // Clear status if no error occurred
            if (statusText.textContent.startsWith('Listening')) {
                statusText.textContent = '';
            }
        };

    } else {
        // Fallback for browsers without speech recognition
        voiceBtn.style.display = 'none';
        statusText.textContent = 'Voice input not supported in this browser.';
    }
});
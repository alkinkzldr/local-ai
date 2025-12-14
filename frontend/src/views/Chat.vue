<script setup>
</script>

<template>
  <div class="chat-container">
    <!-- Empty state -->
    <div class="empty-state">
      <div class="empty-content">
        <div class="logo-icon">AI</div>
        <h1>How can I help you today?</h1>
        <p>Start a conversation with your local AI assistant</p>
      </div>
    </div>

    <!-- Input area -->
    <div class="input-area">
      <div class="input-container">
        <textarea placeholder="Send a message" rows="1"></textarea>

        <div class="input-controls">
          <button class="control-btn attachment-btn" title="Add attachment">+</button>

          <div class="model-selector">
            <button class="control-btn model-btn">
              <span>GPT-4</span>
              <span class="chevron">v</span>
            </button>
          </div>

          <button class="control-btn send-btn" title="Send message">^</button>
        </div>
      </div>
      <p class="disclaimer">AI can make mistakes. Consider checking important information.</p>
    </div>
  </div>
</template>

<style scoped>
.chat-container {
  display: flex;
  flex-direction: column;
  height: 100vh;
  margin-left: 60px;
  background-color: var(--color-950);
}

/* Empty state */
.empty-state {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
}

.empty-content {
  text-align: center;
  color: var(--color-550);
}

.logo-icon {
  width: 64px;
  height: 64px;
  margin: 0 auto 1.5rem;
  background-color: var(--color-850);
  border-radius: 1rem;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.5rem;
  font-weight: 600;
  color: var(--color-450);
}

.empty-content h1 {
  font-size: 1.75rem;
  font-weight: 600;
  color: var(--color-350);
  margin: 0 0 0.5rem;
}

.empty-content p {
  font-size: 1rem;
  margin: 0;
  color: var(--color-650);
}

/* Input area */
.input-area {
  padding: 1rem 1.5rem 1.5rem;
  display: flex;
  flex-direction: column;
  align-items: center;
}

.input-container {
  width: 100%;
  max-width: 768px;
  background-color: var(--color-850);
  border: 1px solid var(--color-750);
  border-radius: 1.5rem;
  padding: 0.75rem 1rem;
  display: flex;
  align-items: flex-end;
  gap: 0.75rem;
  transition: border-color 0.2s, box-shadow 0.2s, transform 0.2s;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}

.input-container:focus-within {
  border-color: var(--color-650);
  box-shadow: 0 6px 20px rgba(0, 0, 0, 0.25);
  transform: translateY(-1px);
}

.input-container textarea {
  flex: 1;
  padding: 0.5rem 0;
  border: none;
  background: transparent;
  color: var(--color-350);
  font-size: 1rem;
  font-family: inherit;
  resize: none;
  min-height: 24px;
  max-height: 200px;
  line-height: 1.5;
}

.input-container textarea:focus {
  outline: none;
}

.input-container textarea::placeholder {
  color: var(--color-650);
}

.input-controls {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  flex-shrink: 0;
}

.control-btn {
  height: 36px;
  border: none;
  border-radius: 0.75rem;
  background-color: transparent;
  color: var(--color-550);
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: background-color 0.15s, color 0.15s;
}

.control-btn:hover {
  background-color: var(--color-750);
  color: var(--color-350);
}

.attachment-btn {
  width: 36px;
  font-size: 1.25rem;
  font-weight: 300;
}

.model-selector {
  position: relative;
}

.model-btn {
  padding: 0 0.75rem;
  gap: 0.5rem;
  font-size: 0.8125rem;
  font-weight: 500;
}

.model-btn span {
  white-space: nowrap;
}

.model-btn .chevron {
  font-size: 0.625rem;
  transition: transform 0.2s;
}

.send-btn {
  width: 36px;
  background-color: var(--color-450);
  color: var(--color-950);
  font-size: 1rem;
  font-weight: 600;
}

.send-btn:hover {
  background-color: var(--color-350);
}

.disclaimer {
  margin: 0.75rem 0 0;
  font-size: 0.75rem;
  color: var(--color-650);
}

/* Responsive */
@media (max-width: 768px) {
  .chat-container {
    margin-left: 0;
  }

  .input-area {
    padding: 1rem;
  }

  .empty-content h1 {
    font-size: 1.5rem;
  }

  .model-btn span:first-child {
    display: none;
  }

  .model-btn {
    width: 36px;
    padding: 0;
  }
}
</style>

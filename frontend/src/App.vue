<script setup>
import { FontAwesomeIcon } from '@fortawesome/vue-fontawesome'
import { faComments, faPlus, faGear } from '@fortawesome/free-solid-svg-icons'
</script>

<template>
  <nav class="app-sidebar">
    <div class="sidebar-top">
      <button class="sidebar-btn new-chat" title="New Chat">
        <FontAwesomeIcon :icon="faPlus" />
      </button>
      <button class="sidebar-btn" title="Chats">
        <FontAwesomeIcon :icon="faComments" />
      </button>
    </div>
    <div class="sidebar-bottom">
      <button class="sidebar-btn" title="Settings">
        <FontAwesomeIcon :icon="faGear" />
      </button>
    </div>
  </nav>
  <router-view />
</template>

<style scoped>
.app-sidebar {
  position: fixed;
  top: 0;
  left: 0;
  width: 60px;
  height: 100vh;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  align-items: center;
  padding: 1rem 0;
  z-index: 1000;
  background-color: var(--webpage-850);
  border-right: 1px solid var(--webpage-750);
}

.sidebar-top,
.sidebar-bottom {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 0.5rem;
}

.sidebar-btn {
  width: 40px;
  height: 40px;
  border: none;
  border-radius: 0.5rem;
  background-color: transparent;
  color: var(--webpage-550);
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.1rem;
  transition: background-color 0.2s, color 0.2s;
}

.sidebar-btn:hover {
  background-color: var(--webpage-750);
  color: var(--webpage-350);
}

.sidebar-btn.new-chat {
  background-color: var(--webpage-450);
  color: var(--webpage-950);
}

.sidebar-btn.new-chat:hover {
  background-color: var(--webpage-350);
}
</style>

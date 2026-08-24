<template>
  <nav>
    <router-link to="/">جستجوی ملک</router-link> |
    <router-link to="/add-property">افزودن ملک</router-link> |
    <router-link v-if="!token" to="/login">ورود</router-link>
    <button v-else @click="logout">خروج</button>
  </nav>

  <router-view />
</template>

<script setup>
import { token, logout } from './stores/auth'
</script>
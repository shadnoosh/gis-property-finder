import { createRouter, createWebHistory } from 'vue-router'
import HomeView from '../views/HomeView.vue'
import PropertyDetailView from '../views/PropertyDetailView.vue'
import LoginView from '../views/LoginView.vue'
import AddPropertyView from '../views/AddPropertyView.vue'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: '/', component: HomeView },
    { path: '/properties/:id', component: PropertyDetailView },
    { path: '/login', component: LoginView },
    { path: '/add-property', component: AddPropertyView, meta:{
        requiresAuth: true,
      },},
  ],
})

export default router
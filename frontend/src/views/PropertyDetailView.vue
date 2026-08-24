<template>
  <div>
    <router-link to="/">بازگشت به نقشه</router-link>

    <div v-if="property">
      <h1>{{ property.properties.title }}</h1>
      <p>{{ property.properties.description }}</p>
      <p>قیمت: {{ property.properties.price }} تومان</p>
      <p>متراژ: {{ property.properties.area }} متر</p>
      <p>آدرس: {{ property.properties.address }}</p>

      <div v-for="image in property.properties.images" :key="image.id">
        <img :src="`http://localhost:8000${image.image}`" width="300" />
      </div>
    </div>

    <div v-else>
      در حال بارگذاری...
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'

const route = useRoute()
const property = ref(null)

onMounted(async () => {
  const response = await fetch(`http://localhost:8000/api/properties/${route.params.id}/`)
  property.value = await response.json()
})
</script>
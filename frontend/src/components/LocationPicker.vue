<template>
  <div ref="mapContainer" style="height: 400px; width: 100%;"></div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue'
import L from 'leaflet'
import 'leaflet/dist/leaflet.css'

delete L.Icon.Default.prototype._getIconUrl

L.Icon.Default.mergeOptions({
  iconUrl: new URL('leaflet/dist/images/marker-icon.png', import.meta.url).href,
  shadowUrl: new URL('leaflet/dist/images/marker-shadow.png', import.meta.url).href,
})

const props = defineProps({
  modelValue: { type: Object, default: null },
})
const emit = defineEmits(['update:modelValue'])

const mapContainer = ref(null)
let map = null
let marker = null

onMounted(() => {
  map = L.map(mapContainer.value).setView([32.6546, 51.6680], 13)

  L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
    attribution: '&copy; OpenStreetMap contributors'
  }).addTo(map)

  map.on('click', (e) => {
    emit('update:modelValue', { lat: e.latlng.lat, lng: e.latlng.lng })
  })
})

watch(() => props.modelValue, (value) => {
  if (marker) map.removeLayer(marker)
  if (value) {
    marker = L.marker([value.lat, value.lng]).addTo(map)
  }
})
</script>
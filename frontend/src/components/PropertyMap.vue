<template>
  <div ref="mapContainer" style="height: 500px; width: 100%;"></div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue'
import { useRouter } from 'vue-router'
import 'leaflet/dist/leaflet.css'
import L from 'leaflet'

const router = useRouter()



delete L.Icon.Default.prototype._getIconUrl

L.Icon.Default.mergeOptions({
  iconRetinaUrl: new URL('leaflet/dist/images/marker-icon-2x.png', import.meta.url).href,
  iconUrl: new URL('leaflet/dist/images/marker-icon.png', import.meta.url).href,
  shadowUrl: new URL('leaflet/dist/images/marker-shadow.png', import.meta.url).href,
  iconSize: [25, 41],
  iconAnchor: [12, 41],
  popupAnchor: [1, -34],
  shadowSize: [41, 41],
})

const props = defineProps({
  properties: { type: Array, default: () => [] },
  centerPoint: { type: Object, default: null },
})
const emit= defineEmits(['mapClick'])

const mapContainer = ref(null)
let map = null

onMounted(() => {
  map = L.map(mapContainer.value).setView([32.6546, 51.6680], 13)

  L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
    attribution: '&copy; OpenStreetMap contributors'
  }).addTo(map)
  map.on('click', (e) => {
  emit('mapClick', { lat: e.latlng.lat, lng: e.latlng.lng })
})

  addMarkers()
})

let markers = []

function addMarkers() {
  markers.forEach((marker) => map.removeLayer(marker))
  markers = []

  props.properties.forEach((property) => {
    const [lng, lat] = property.geometry.coordinates
    const marker = L.marker([lat, lng]).addTo(map)
    marker.bindPopup(`
      <strong>${property.properties.title}</strong><br>
      ${property.properties.price} تومان
      <button class="popup-detail-btn">مشاهده جزئیات</button> 
    `)
    marker.on('popupopen', ()=>{
      const btn=document.querySelector('.popup-detail-btn')
      btn.addEventListener('click' , ()=>{
        router.push(`/properties/${property.id}`)
      })
    })
    markers.push(marker)
  })
}
let centerMarker = null

function updateCenterMarker() {
  if (centerMarker) map.removeLayer(centerMarker)
  if (props.centerPoint) {
    centerMarker = L.circleMarker([props.centerPoint.lat, props.centerPoint.lng], {
      radius: 8,
      color: 'red',
    }).addTo(map)
  }
}
watch(() => props.properties, () => {
  addMarkers()
})
</script>
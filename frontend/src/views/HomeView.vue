<template>
  <div>
    <h1>جستجوی ملک</h1>

    <form @submit.prevent="fetchProperties">
      <select v-model="propertyType">
        <option value="">همه‌ی انواع</option>
        <option value="residential">مسکونی</option>
        <option value="commercial">تجاری</option>
        <option value="industrial">صنعتی</option>
        <option value="land">زمین</option>
      </select>

      <input type="number" v-model="minPrice" placeholder="حداقل قیمت" />
      <input type="number" v-model="maxPrice" placeholder="حداکثر قیمت" />

      <button type="button" @click="startPickingCenter">
        {{ pickingCenter ? 'روی نقشه کلیک کن...' : 'انتخاب مرکز جستجوی شعاعی' }}
      </button>
      <input
        v-if="centerPoint"
        type="number"
        v-model="radiusKm"
        placeholder="شعاع (کیلومتر)"
      />
      <button v-if="centerPoint" type="button" @click="clearCenter">حذف شعاع</button>

      <button type="submit">جستجو</button>
    </form>

    <PropertyMap
      :properties="properties"
      :centerPoint="centerPoint"
      @mapClick="handleMapClick"
    />
  </div>
</template>

<script setup>
import { ref } from 'vue'
import PropertyMap from '../components/PropertyMap.vue'

const properties = ref([])
const propertyType = ref('')
const minPrice = ref('')
const maxPrice = ref('')

const pickingCenter = ref(false)
const centerPoint = ref(null)
const radiusKm = ref('')

function startPickingCenter() {
  pickingCenter.value = true
}

function clearCenter() {
  centerPoint.value = null
  radiusKm.value = ''
}

function handleMapClick(coords) {
  if (pickingCenter.value) {
    centerPoint.value = coords
    pickingCenter.value = false
  }
}

async function fetchProperties() {
  const params = new URLSearchParams()

  if (propertyType.value) params.append('property_type', propertyType.value)
  if (minPrice.value) params.append('min_price', minPrice.value)
  if (maxPrice.value) params.append('max_price', maxPrice.value)

  if (centerPoint.value && radiusKm.value) {
    params.append('center_lat', centerPoint.value.lat)
    params.append('center_lng', centerPoint.value.lng)
    params.append('radius_km', radiusKm.value)
  }

  const response = await fetch(`http://localhost:8000/api/properties/?${params.toString()}`)
  const data = await response.json()
  properties.value = data.features
}
</script>
<template>
  <form @submit.prevent="uploadImage">
    <input
      type="file"
      @change="onFileChange"
      accept="image/*"
    />

    <button
      type="submit"
      :disabled="!selectedFile"
    >
      آپلود عکس
    </button>
  </form>
</template>

<script setup>
import { ref } from 'vue'
import axios from 'axios'

const props = defineProps({
  propertyId: {
    type: [String, Number],
    required: true
  },

  token: {
    type: String,
    required: true
  }
})

const emit = defineEmits(['uploaded'])

const selectedFile = ref(null)

function onFileChange(event) {
  selectedFile.value = event.target.files[0]
}

async function uploadImage() {
  if (!selectedFile.value) {
    return
  }

  const formData = new FormData()

  formData.append('property', props.propertyId)
  formData.append('image', selectedFile.value)

  try {
    const response = await axios.post(
  'http://localhost:8000/api/property-images/',
  formData,
  {
    headers: {
      Authorization: `Bearer ${props.token}`,
    },
  }
)

    console.log('Image uploaded:', response.data)

    emit('uploaded')

    selectedFile.value = null

  } catch (error) {
    console.log('STATUS:', error.response?.status)
    console.log('DATA:', error.response?.data)
    console.log('ERROR:', error)
  }
}
</script>
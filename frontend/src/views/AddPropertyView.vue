<template>
  <div>
    <div v-if="!token">
      باید اول <router-link to="/login">وارد شوی</router-link>.
    </div>

    <div v-else>
      <h1>افزودن ملک جدید</h1>

      <form v-if="!newPropertyId" @submit.prevent="handleSubmit">
        <input v-model="title" placeholder="عنوان" required />

        <select v-model="propertyType">
          <option value="residential">مسکونی</option>
          <option value="commercial">تجاری</option>
          <option value="industrial">صنعتی</option>
          <option value="land">زمین</option>
        </select>

        <select v-model="listingType">
          <option value="for_sale">برای فروش</option>
          <option value="for_rent">برای اجاره</option>
          <option value="sold">فروش رفته</option>
          <option value="rented">اجاره شده</option>

        </select>

        <input
          v-model="price"
          type="number"
          placeholder="قیمت"
          required
        />

        <input
          v-model="area"
          type="number"
          placeholder="متراژ"
          required
        />

        <br />

        <input v-model="address" placeholder="آدرس" />

        <br />

        <p>روی نقشه کلیک کن تا موقعیت ملک مشخص بشه:</p>

        <LocationPicker v-model="location" />

        <button type="submit" :disabled="!location">
          ثبت ملک
        </button>
      </form>

      <div v-else>
        <p style="color: green">
          ملک با موفقیت ثبت شد! حالا می‌تونی عکس اضافه کنی:
        </p>

        <ImageUploadForm
          :propertyId="newPropertyId"
          :token="token"
          @uploaded="onImageUploaded"
        />

        <p>{{ uploadedCount }} عکس آپلود شد.</p>

        <router-link to="/">
          بازگشت به نقشه
        </router-link>
      </div>

      <p v-if="errorMessage" style="color: red">
        {{ errorMessage }}
      </p>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import axios from 'axios'

import { token } from '../stores/auth'
import LocationPicker from '../components/LocationPicker.vue'
import ImageUploadForm from '../components/ImageUploadForm.vue'

const title = ref('')
const propertyType = ref('residential')
const listingType = ref('for_sale')
const price = ref('')
const area = ref('')
const address = ref('')
const location = ref(null)

const errorMessage = ref('')
const newPropertyId = ref(null)
const uploadedCount = ref(0)

async function handleSubmit() {
  errorMessage.value = ''

  const body = {
    type: 'Feature',

    geometry: {
      type: 'Point',
      coordinates: [
        location.value.lng,
        location.value.lat,
      ],
    },

    properties: {
      title: title.value,
      property_type: propertyType.value,
      listing_type: listingType.value,
      price: price.value,
      area: area.value,
      address: address.value,
    },
  }

  try {
    const response = await axios.post(
      'http://localhost:8000/api/properties/',
      body,
      {
        headers: {
          Authorization: `Bearer ${token.value}`,
        },
      }
    )

    console.log('Property created successfully:', response.data)

    newPropertyId.value = response.data.id

  } catch (error) {
    console.log('STATUS:', error.response?.status)
    console.log('DATA:', error.response?.data)
    console.log('HEADERS:', error.response?.headers)
    console.log('ERROR:', error)

    errorMessage.value =
      JSON.stringify(error.response?.data) ||
      'خطا در ثبت ملک'
  }
}

function onImageUploaded() {
  uploadedCount.value += 1
}
</script>
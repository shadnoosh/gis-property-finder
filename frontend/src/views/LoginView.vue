<template>
    <div>
        <h1>ورود</h1>
        <form @submit.prevent="handleLogin">
            <input v-model="username" placeholder="یوزرنیم"/>
            <input v-model="password" type="password" placeholder="پسورد"/>
            <button type="submit">ورود</button>
        </form>
        <p v-if="error" style="color: red">{{ error }}</p>
    </div>
</template>
<script setup>
import {ref} from 'vue'
import {useRouter} from 'vue-router'
import {setToken} from '../stores/auth'
const password = ref('')
const router = useRouter()
const username=ref('')
const error = ref('')

async function handleLogin(){
    error.value=''
    const response = await fetch('http://localhost:8000/api/token/', {
        method:'POST',
        headers:{'Content-Type':'application/json'},
        body:JSON.stringify({username:username.value, password:password.value}),
    })
    if (!response.ok){
        error.value='یوزرنیم یا پسورد اشتباه است'
        return
    }
    const data=await response.json()
    setToken(data.access)
    router.push('/add-property')
}
</script>
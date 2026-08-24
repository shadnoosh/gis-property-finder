import {ref} from 'vue'

export const token=ref(localStorage.getItem('token' )|| '')
export function setToken(value){
    token.value=value
    localStorage.setItem('token', value)

}
export function logout(){
    token.value=''
    localStorage.removeItem('token')
}
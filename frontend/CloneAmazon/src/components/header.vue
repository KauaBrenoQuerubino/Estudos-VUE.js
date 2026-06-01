<template>
    <header>
        
        <img src="" alt="Logo">
    
        <div class="infos">
            {{ nome }} | {{ email }}
        </div>

    </header>
    
</template>

<script setup>
import { ref, onMounted } from 'vue';

const nome = ref(null);
const email = ref(null);

onMounted(() => {
    fetch("http://127.0.0.1:8000/usuario/8")
    .then(res => res.json())
    .then(data => {
        nome.value = data[1];
        email.value = data[2];
    })
    .catch(err => console.error(err));
});
</script>

<style scoped>
    
    .container{
        width: 100%;
        height: 30px;

        display: flex;

        align-items: center;
        justify-content: space-between;


    }

</style>
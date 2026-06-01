<template>

<div class="form">
    <input type="text" v-model="nome">
    <input type="email" v-model="email">
    <input type="password" v-model="senha">
    <button @click="enviarDado">Enviar</button>
</div>

</template>

<script setup>
import { ref } from 'vue';

    const nome = ref('');
    const email = ref('');
    const senha = ref('');

    function enviarDado(){

        fetch("http://127.0.0.1:8000/usuario/", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                id: 0,
                nome:nome.value,
                email:email.value,
                senha:senha.value
            })
        }).then(res => res.json()).then(data => {
            console.log(data)
        })

    }

</script>
<template>
  <div class="io-pub">
    <PageHeader :title="t('confirmEmail.title')" back="/login" :fishy="false" />
    <div class="io io-bar-pad">
      <ul class="io-list">
        <li v-if="status === 'ok'" class="io-row" role="status"><span class="io-o t-ok"><Check :size="24" aria-hidden="true" /></span><span class="io-rt"><b>{{ t('confirmEmail.io.okTitle') }}</b><span>{{ t('confirmEmail.success') }}</span></span></li>
        <li v-else class="io-row" role="alert"><span class="io-o t-dg"><X :size="24" aria-hidden="true" /></span><span class="io-rt"><b>{{ t('confirmEmail.io.errTitle') }}</b><span>{{ t('confirmEmail.error') }}</span></span></li>
      </ul>
      <div class="io-bar"><div class="io-bar-in">
        <RouterLink to="/login" class="io-main"><Check :size="26" aria-hidden="true" /> {{ t('login.io.enter') }}</RouterLink>
      </div></div>
    </div>
  </div>
</template>

<script setup>
import { RouterLink, useRoute } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { Check, X } from 'lucide-vue-next'
import PageHeader from '../components/PageHeader.vue'
import '../assets/io-simple.css'

const { t } = useI18n()
const route = useRoute()
const status = route.query.status || 'error'
</script>

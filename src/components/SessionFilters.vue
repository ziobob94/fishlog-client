<template>
  <!-- Scegli le giornate (D10): cerca, tipo di pesca, dal giorno al giorno -->
  <div class="gs-filters">
    <label class="gs-f">
      <span class="fs-lab">{{ t('giornate.filters.search') }}</span>
      <span class="fs-inp-ic">
        <Search :size="22" aria-hidden="true" />
        <input :value="modelValue.search" type="search" class="fs-inp" :placeholder="t('giornate.filters.searchPh')" @input="update('search', $event.target.value)" />
      </span>
    </label>

    <div class="gs-f">
      <span id="gf-kind" class="fs-lab">{{ t('giornate.filters.kind') }}</span>
      <div class="fs-chips" role="group" aria-labelledby="gf-kind">
        <button type="button" :aria-pressed="!modelValue.technique" @click="update('technique', '')">{{ t('giornate.filters.allKinds') }}</button>
        <button v-for="tq in TECHNIQUES" :key="tq.v" type="button" :aria-pressed="modelValue.technique === tq.v" @click="update('technique', tq.v)">{{ tq.l }}</button>
      </div>
    </div>

    <div class="fs-two">
      <label class="gs-f">
        <span class="fs-lab">{{ t('giornate.filters.from') }}</span>
        <span class="fs-inp-ic"><CalendarDays :size="22" aria-hidden="true" /><input :value="modelValue.dateFrom" type="date" class="fs-inp" @change="update('dateFrom', $event.target.value)" /></span>
      </label>
      <label class="gs-f">
        <span class="fs-lab">{{ t('giornate.filters.to') }}</span>
        <span class="fs-inp-ic"><CalendarDays :size="22" aria-hidden="true" /><input :value="modelValue.dateTo" type="date" class="fs-inp" @change="update('dateTo', $event.target.value)" /></span>
      </label>
    </div>

    <button type="button" class="sx-btn m-press" :disabled="!hasFilters" @click="$emit('reset')"><X :size="22" aria-hidden="true" /> {{ t('giornate.filters.clear') }}</button>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { useI18n } from 'vue-i18n'
import { X, Search, CalendarDays } from 'lucide-vue-next'

const { t } = useI18n()
const props = defineProps({ modelValue: { type: Object, required: true } })
const emit = defineEmits(['update:modelValue', 'reset'])

const TECHNIQUES = [
  { v: 'surfcasting', l: 'Surfcasting' }, { v: 'feeder', l: 'Feeder' },
  { v: 'spinning', l: 'Spinning' }, { v: 'bolentino', l: 'Bolentino' },
  { v: 'mosca', l: 'Mosca' }, { v: 'altro', l: 'Altro' }
]
const hasFilters = computed(() => !!(props.modelValue.search || props.modelValue.technique || props.modelValue.dateFrom || props.modelValue.dateTo))
function update(key, value) { emit('update:modelValue', { ...props.modelValue, [key]: value }) }
</script>

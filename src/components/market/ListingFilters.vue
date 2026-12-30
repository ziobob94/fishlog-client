<template>
  <!-- G10 · Trova quello giusto: cosa, com'è, dove, prezzo, come vederli. Ogni scelta si tocca; «Mostra» sta in fondo alla pagina. -->
  <div class="mk-filters">
    <section>
      <span class="fs-lab" id="lf-what">{{ t('market.find.what') }}</span>
      <div class="mk-chips" role="group" aria-labelledby="lf-what">
        <button type="button" :aria-pressed="!modelValue.category" @click="update('category', '')">{{ t('market.find.allThings') }}</button>
        <button v-for="c in categories" :key="c" type="button" :aria-pressed="modelValue.category === c" @click="update('category', modelValue.category === c ? '' : c)">{{ t(`market.categories.${c}`) }}</button>
      </div>
    </section>

    <section>
      <span class="fs-lab" id="lf-cond">{{ t('market.find.cond') }}</span>
      <div class="mk-chips" role="group" aria-labelledby="lf-cond">
        <button type="button" :aria-pressed="!modelValue.condition" @click="update('condition', '')">{{ t('market.filters.allConditions') }}</button>
        <button v-for="c in ['nuovo', 'usato']" :key="c" type="button" :aria-pressed="modelValue.condition === c" @click="update('condition', modelValue.condition === c ? '' : c)">{{ t(`market.condition.${c}`) }}</button>
      </div>
    </section>

    <section v-if="showLocation">
      <label class="fs-lab" for="lf-where">{{ t('market.find.where') }}</label>
      <PlaceInput id="lf-where" :model-value="modelValue.location" plain :placeholder="t('market.filters.locationPlaceholder')" @update:model-value="x => update('location', x)" />
    </section>

    <div class="fs-two">
      <label><span class="fs-lab">{{ t('market.find.from') }}</span>
        <input :value="modelValue.priceMin" type="number" inputmode="decimal" min="0" class="fs-inp" placeholder="0" @input="update('priceMin', $event.target.value)" /></label>
      <label><span class="fs-lab">{{ t('market.find.to') }}</span>
        <input :value="modelValue.priceMax" type="number" inputmode="decimal" min="0" class="fs-inp" placeholder="100" @input="update('priceMax', $event.target.value)" /></label>
    </div>

    <section>
      <span class="fs-lab" id="lf-view">{{ t('market.find.how') }}</span>
      <div class="mk-pick" role="group" aria-labelledby="lf-view">
        <button v-for="o in VIEWS" :key="o.v" type="button" :aria-pressed="view === o.v" @click="$emit('update:view', o.v)">
          <component :is="o.icon" :size="26" aria-hidden="true" />{{ t(`market.view.${o.v}`) }}
        </button>
      </div>
    </section>

    <button v-if="hasFilters" type="button" class="sx-btn m-press" @click="$emit('reset')"><X :size="22" aria-hidden="true" /> {{ t('market.find.reset') }}</button>
  </div>
</template>

<script setup>
import PlaceInput from '../form/PlaceInput.vue'
import { computed } from 'vue'
import { useI18n } from 'vue-i18n'
import { X, LayoutGrid, List, Image, Grid3x3 } from 'lucide-vue-next'
import { hasAnyFilter } from '../../utils/marketFlow.js'
import '../../assets/weather-simple.css'
import '../../assets/fishing-simple.css'
import '../../assets/market-simple.css'

const { t } = useI18n()
const props = defineProps({
  modelValue: { type: Object, required: true },
  view: { type: String, default: 'grid' },
  categories: { type: Array, default: () => [] },
  showLocation: { type: Boolean, default: true }
})
const emit = defineEmits(['update:modelValue', 'update:view', 'reset'])
const VIEWS = [{ v: 'grid', icon: LayoutGrid }, { v: 'list', icon: List }, { v: 'large', icon: Image }, { v: 'grid3', icon: Grid3x3 }]
const hasFilters = computed(() => hasAnyFilter({ ...props.modelValue, search: '' }) || !!props.modelValue.search)
function update(key, value) { emit('update:modelValue', { ...props.modelValue, [key]: value }) }
</script>

<style scoped>
.mk-filters { display: grid; gap: 18px; min-width: 0; }
</style>

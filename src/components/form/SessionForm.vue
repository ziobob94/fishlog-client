<template>
  <form @submit.prevent="handleSubmit" class="session-form" :class="{ 'is-menu': menuMode }" novalidate>

    <!-- ═══ NUOVA USCITA: solo l'essenziale (luogo, quando, ambiente, tecnica) ═══ -->
    <div v-if="mode === 'essential'" class="essential fs-page fs-tall">
      <!-- Dove peschi? (B1): «Sei qui» con il posto, poi «Un mio posto» e «Un altro posto» -->
      <section v-if="hasPlace" class="fs-here" :aria-label="placeSource === 'here' ? t('fishing.where.here') : t('fishing.where.chosen')">
        <div class="fs-here-top">
          <span class="sx-o sx-o-sea" aria-hidden="true"><MapPin :size="26" /></span>
          <span class="sx-rt"><b>{{ placeSource === 'here' ? t('fishing.where.here') : t('fishing.where.chosen') }}</b><span>{{ f.location.name }}</span></span>
          <span class="fs-here-tick" aria-hidden="true"><Check :size="26" :stroke-width="3" /></span>
        </div>
        <svg class="fs-map" viewBox="0 0 330 130" role="img" :aria-label="t('fishing.where.mapAlt')">
          <rect width="330" height="130" fill="#9ad8de" /><path d="M0 70c40-16 90-8 140 6s120 20 190-6v60H0Z" fill="#f2dcb0" /><path d="M0 92c60-10 120 6 180 14s100 4 150-8v32H0Z" fill="#d9e8bf" /><path d="M215 84l14 46" stroke="#fff" stroke-width="5" stroke-linecap="round" /><path d="M20 112c70-10 160 2 300-8" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" />
          <path d="M165 22a14 14 0 0 1 14 14c0 11-14 28-14 28s-14-17-14-28a14 14 0 0 1 14-14Z" fill="#c8431b" stroke="#2b1d14" stroke-width="2.5" /><circle cx="165" cy="36" r="5" fill="#fff" />
        </svg>
      </section>
      <button v-else type="button" class="sx-btn sx-btn-here m-press" :disabled="!canAutoFill || autoFilling || gpsLoading" @click="autoFillWeatherAndSea">
        <span v-if="autoFilling || gpsLoading" class="m-spinner" style="width:20px;height:20px"></span><MapPin v-else :size="24" aria-hidden="true" />
        {{ gpsLoading || autoFilling ? t('fishing.where.detecting') : t('fishing.where.hereFind') }}
      </button>
      <p v-if="autoFillMsg" class="fs-hint" :class="autoFillMsg.type === 'error' ? 'fs-err' : ''" role="status">{{ autoFillMsg.text }}</p>
      <p v-if="geocodeMsg" class="fs-hint">{{ geocodeMsg }}</p>

      <ul class="sx-list" role="list">
        <li>
          <button type="button" class="sx-row m-press" @click="mineOpen = true">
            <span class="sx-o sx-o-sun" aria-hidden="true"><Star :size="24" /></span>
            <span class="sx-rt"><b>{{ t('fishing.where.mine') }}</b><span>{{ t('fishing.where.mineSub') }}</span></span>
            <ChevronRight :size="22" class="sx-chev" aria-hidden="true" />
          </button>
        </li>
        <li>
          <button type="button" class="sx-row m-press" :aria-expanded="otherOpen" @click="otherOpen = !otherOpen">
            <span class="sx-o sx-o-sea" aria-hidden="true"><Search :size="24" /></span>
            <span class="sx-rt"><b>{{ t('fishing.where.other') }}</b><span>{{ t('fishing.where.otherSub') }}</span></span>
            <ChevronRight :size="22" class="sx-chev" aria-hidden="true" :style="otherOpen ? 'transform: rotate(90deg)' : ''" />
          </button>
        </li>
      </ul>
      <section v-if="otherOpen || essErr.where" class="fs-own">
        <label class="fs-lab" for="ess-where">{{ t('fishing.where.other') }}</label>
        <PlaceInput id="ess-where" v-model="f.location.name" v-model:lat="f.location.coords.lat" v-model:lng="f.location.coords.lng" plain :invalid="!!essErr.where" required :placeholder="t('fishing.where.otherPlaceholder')" @place="p => { placeSource = 'other'; applyPlace(p) }" ref="whereInput" />
        <p v-if="essErr.where" id="ess-where-err" class="fs-err" role="alert">{{ t('sessionForm.essential.whereRequired') }}</p>
        <button type="button" class="sx-btn m-press" @click="whereInput?.openMap()"><Globe :size="22" aria-hidden="true" /> {{ t('fishing.where.pickMap') }}</button>
      </section>

      <section>
        <span class="fs-lab" id="ess-water">{{ t('fishing.where.water') }}</span>
        <div class="fs-chips" role="group" aria-labelledby="ess-water">
          <button v-for="w in WATER_CHIPS" :key="w.v" type="button" :aria-pressed="f.waterType === w.v" @click="f.waterType = f.waterType === w.v ? '' : w.v">{{ w.l }}</button>
        </div>
      </section>

      <section>
        <span class="fs-lab" id="ess-tech">{{ t('fishing.where.how') }}</span>
        <div class="fs-chips" role="group" aria-labelledby="ess-tech">
          <button v-for="t2 in TECHNIQUES" :key="t2.v" type="button" :aria-pressed="f.technique === t2.v" @click="f.technique = f.technique === t2.v ? '' : t2.v">{{ t2.l }}</button>
        </div>
      </section>

      <!-- Quando: di norma «adesso»; si cambia solo se serve (e quando la giornata è già passata) -->
      <section class="fs-own">
        <div class="fs-here-top">
          <span class="sx-o" aria-hidden="true"><Clock :size="24" /></span>
          <span class="sx-rt"><b>{{ t('fishing.where.when') }}</b><span>{{ concluded ? t('fishing.where.pastDay') : (whenOpen ? '' : whenSummary) }}</span></span>
          <button v-if="!concluded" type="button" class="fs-link" :aria-expanded="whenOpen" @click="whenOpen = !whenOpen">{{ t('fishing.where.whenChange') }}</button>
        </div>
        <template v-if="whenOpen || concluded || essErr.date">
          <div class="fs-two">
            <label><span class="fs-lab">{{ t('sessionForm.fields.dateLabel') }}</span><input id="ess-date" v-model="f.date" type="date" class="fs-inp" :aria-invalid="essErr.date || undefined" /></label>
            <label><span class="fs-lab">{{ t('sessionForm.fields.startTimeLabel') }}</span><input v-model="f.startTime" type="time" class="fs-inp" /></label>
          </div>
          <p v-if="essErr.date" class="fs-err" role="alert">{{ t('sessionForm.essential.dateRequired') }}</p>
          <div v-if="concluded" class="fs-two">
            <label><span class="fs-lab">{{ t('sessionForm.fields.endTimeLabel') }}</span><input id="ess-end" v-model="f.endTime" type="time" class="fs-inp" /></label>
            <label><span class="fs-lab">{{ t('sessionMenu.endDateLabel') }}</span><input id="ess-end-date" v-model="f.endDate" type="date" :min="f.date || undefined" class="fs-inp" /></label>
          </div>
        </template>
      </section>

      <BottomSheet v-model="mineOpen" :label="t('fishing.where.mine')">
        <div class="fs-sheet">
          <h2>{{ t('fishing.where.mine') }}</h2>
          <p v-if="!favorites.places.length" class="sx-note">{{ t('fishing.where.noSaved') }}</p>
          <ul v-else class="sx-list" role="list">
            <li v-for="p in favorites.places" :key="p.id">
              <button type="button" class="sx-row m-press" @click="pickMine(p)">
                <span class="sx-o sx-o-sun" aria-hidden="true"><Star :size="24" /></span>
                <span class="sx-rt"><b>{{ p.name }}</b></span>
                <ChevronRight :size="22" class="sx-chev" aria-hidden="true" />
              </button>
            </li>
          </ul>
        </div>
      </BottomSheet>
    </div>

    <!-- ═══ CAMBIA I DATI (D4–D7, D12–D15): elenco di voci, una pagina per voce ═══ -->
    <div v-else-if="menuMode" class="gs-page gs-form gs-stack">
      <PageHeader :title="pageTitle" :subtitle="pageSub" back tone="gior" />

      <!-- D4: elenco -->
      <template v-if="!activeSection">
        <button type="button" class="sx-btn m-press" :disabled="!canAutoFill || autoFilling || gpsLoading" @click="autoFillWeatherAndSea">
          <span v-if="autoFilling || gpsLoading" class="m-spinner" style="width:20px;height:20px"></span><MapPin v-else :size="22" aria-hidden="true" />
          {{ gpsLoading ? t('sessionForm.fields.gpsDetecting') : (autoFilling ? t('sessionForm.autoFill.loading') : t('giornate.edit.fillAuto')) }}
        </button>
        <p v-if="autoFillMsg" class="fs-hint" :class="autoFillMsg.type === 'error' ? 'fs-err' : ''" :role="autoFillMsg.type === 'error' ? 'alert' : 'status'">{{ autoFillMsg.text }}</p>
        <ul class="sx-list" role="list">
          <li v-for="r in rowsMain" :key="r.id">
            <component :is="r.to ? 'RouterLink' : 'button'" v-bind="r.to ? { to: r.to } : { type: 'button' }" class="sx-row m-press" @click="r.to ? null : openSection(r.id)">
              <span class="sx-o" :class="r.cls" aria-hidden="true"><component :is="r.icon" :size="24" /></span>
              <span class="sx-rt"><b>{{ r.title }}</b><span>{{ r.sub }}</span></span>
              <Check v-if="r.done" :size="24" :stroke-width="3" class="gs-ok" :aria-label="t('sessionForm.menu.filled')" />
              <ChevronRight :size="22" class="sx-chev" aria-hidden="true" />
            </component>
          </li>
        </ul>
        <h2 class="sx-h">{{ t('giornate.edit.ifYouLike') }}</h2>
        <ul class="sx-list" role="list">
          <li v-for="r in rowsMore" :key="r.id">
            <component :is="r.to ? 'RouterLink' : 'button'" v-bind="r.to ? { to: r.to } : { type: 'button' }" class="sx-row m-press" @click="r.to ? null : openSection(r.id)">
              <span class="sx-o" :class="r.cls" aria-hidden="true"><component :is="r.icon" :size="24" /></span>
              <span class="sx-rt"><b>{{ r.title }}</b><span>{{ r.sub }}</span></span>
              <Check v-if="r.done" :size="24" :stroke-width="3" class="gs-ok" :aria-label="t('sessionForm.menu.filled')" />
              <ChevronRight :size="22" class="sx-chev" aria-hidden="true" />
            </component>
          </li>
        </ul>
        <p class="sx-tip"><HelpCircle :size="22" aria-hidden="true" /><span>{{ t('giornate.edit.tip') }}</span></p>
        <div v-if="!online || error" class="fs-banner" :class="{ 'fs-banner-dg': online }" role="alert">
          <WifiOff v-if="!online" :size="22" aria-hidden="true" /><AlertTriangle v-else :size="22" aria-hidden="true" />
          <span>{{ !online ? t('sessionMenu.offline') : t('sessionMenu.saveError') }}</span>
          <button v-if="online" type="button" :disabled="saving" @click="handleSubmit">{{ t('sessionMenu.retry') }}</button>
        </div>
        <button type="button" class="sx-btn gs-danger m-press" @click="askDelete = true"><Trash2 :size="22" aria-hidden="true" /> {{ t('giornate.edit.delete') }}</button>
      </template>

      <!-- Una voce -->
      <template v-else>
        <!-- D5: Quando e dove -->
        <template v-if="activeSection === 'general'">
          <section>
            <label class="fs-lab" for="loc-name">{{ t('giornate.edit.placeName') }}</label>
            <PlaceInput id="loc-name" v-model="f.location.name" v-model:lat="f.location.coords.lat" v-model:lng="f.location.coords.lng" plain :invalid="errPlace" required :placeholder="t('sessionForm.fields.locationNamePlaceholder')" @place="applyPlace" ref="placeInput" />
            <p v-if="errPlace" class="fs-err" role="alert">{{ t('sessionMenu.placeRequired') }}</p>
            <p v-if="geocodeMsg" class="fs-hint" role="status">{{ geocodeMsg }}</p>
          </section>
          <div class="fs-two">
            <button type="button" class="sx-btn m-press" :disabled="gpsLoading" @click="detectGPS"><MapPin :size="22" aria-hidden="true" /> {{ t('giornate.edit.here') }}</button>
            <button type="button" class="sx-btn m-press" @click="placeInput?.openMap()"><Globe :size="22" aria-hidden="true" /> {{ t('giornate.edit.onMap') }}</button>
          </div>
          <label><span class="fs-lab">{{ t('giornate.edit.day') }}</span><input id="mp-date" v-model="f.date" type="date" class="fs-inp" :aria-invalid="errDate || undefined" /></label>
          <p v-if="errDate" class="fs-err" role="alert">{{ t('sessionForm.essential.dateRequired') }}</p>
          <div class="fs-two">
            <label><span class="fs-lab">{{ t('giornate.edit.from') }}</span><input v-model="f.startTime" type="time" class="fs-inp" /></label>
            <label><span class="fs-lab">{{ t('giornate.edit.to') }}</span><input id="mp-end" v-model="f.endTime" type="time" class="fs-inp" :aria-invalid="endBeforeStart || undefined" /></label>
          </div>
          <div class="fs-switch">
            <span class="sx-rt"><b>{{ t('giornate.edit.nextDay') }}</b><span>{{ t('giornate.edit.nextDaySub') }}</span></span>
            <div class="fs-seg2" role="group" :aria-label="t('giornate.edit.nextDay')">
              <button type="button" :aria-pressed="nextDay" @click="setNextDay(true)">{{ t('giornate.edit.yes') }}</button>
              <button type="button" :aria-pressed="!nextDay" @click="setNextDay(false)">{{ t('giornate.edit.no') }}</button>
            </div>
          </div>
          <label v-if="nextDay"><span class="fs-lab">{{ t('sessionMenu.endDateLabel') }}</span><input id="mp-end-date" v-model="f.endDate" type="date" :min="f.date || undefined" class="fs-inp" /></label>
          <p v-if="endBeforeStart" class="fs-err" role="alert">{{ t('sessionMenu.endBeforeStart') }}</p>
          <p v-if="durationHint" class="fs-hint">{{ durationHint }}</p>
          <section><span id="mp-wtype" class="fs-lab">{{ t('fishing.where.water') }}</span>
            <div class="fs-chips" role="group" aria-labelledby="mp-wtype"><button v-for="w in WATER_CHIPS" :key="w.v" type="button" :aria-pressed="f.waterType === w.v" @click="f.waterType = f.waterType === w.v ? '' : w.v">{{ w.l }}</button></div>
          </section>
          <section><span id="mp-tech" class="fs-lab">{{ t('giornate.edit.how') }}</span>
            <div class="fs-chips" role="group" aria-labelledby="mp-tech"><button v-for="x in TECHNIQUES" :key="x.v" type="button" :aria-pressed="f.technique === x.v" @click="f.technique = f.technique === x.v ? '' : x.v">{{ x.l }}</button></div>
          </section>
          <label><span class="fs-lab">{{ t('giornate.edit.titleQ') }}</span>
            <span class="fs-inp-ic"><Pencil :size="22" aria-hidden="true" /><input id="mp-title-inp" v-model="f.title" type="text" class="fs-inp" :placeholder="t('giornate.edit.titlePh')" /></span></label>
        </template>

        <!-- Com'è andata -->
        <template v-else-if="activeSection === 'rating'">
          <section class="sx-card">
            <div class="fs-fishycard"><Fishy :expr="f.rating >= 3 ? 'contento' : 'riposo'" :size="96" /><h2>{{ f.rating ? ratingWords[f.rating - 1] : t('giornate.edit.howQ') }}</h2></div>
            <div class="fs-stars" role="group" :aria-label="t('sessionForm.fields.ratingLabel')">
              <button v-for="n in 5" :key="n" type="button" class="fs-star" :class="{ on: n <= f.rating }" :aria-label="t('fishing.close.star', { n })" :aria-pressed="n <= f.rating" @click="f.rating = f.rating === n ? 0 : n">
                <svg viewBox="0 0 24 24" stroke-width="1.8" stroke-linejoin="round"><path d="M12 3l2.7 5.8 6.3.7-4.7 4.3 1.3 6.2L12 16.9 6.4 20l1.3-6.2L3 9.5l6.3-.7z" /></svg>
              </button>
            </div>
            <p class="sx-mu">{{ t('sessionMenu.ratingTip') }}</p>
          </section>
        </template>

        <!-- D6: Mare e tempo -->
        <template v-else-if="activeSection === 'seaweather'">
          <button type="button" class="sx-btn m-press" :disabled="!canAutoFill || autoFilling || gpsLoading" @click="autoFillWeatherAndSea">
            <span v-if="autoFilling || gpsLoading" class="m-spinner" style="width:20px;height:20px"></span><RefreshCw v-else :size="22" aria-hidden="true" /> {{ t('giornate.edit.recheck') }}
          </button>
          <p v-if="autoFillMsg" class="fs-hint" :class="autoFillMsg.type === 'error' ? 'fs-err' : ''" :role="autoFillMsg.type === 'error' ? 'alert' : 'status'">{{ autoFillMsg.text }}</p>
          <section v-if="isSea"><span id="mp-sea" class="fs-lab">{{ t('giornate.edit.seaQ') }}</span>
            <div class="fs-chips" role="group" aria-labelledby="mp-sea"><button v-for="x in SEA_CHIPS" :key="x.v" type="button" :aria-pressed="f.sea.seaState === x.v" @click="f.sea.seaState = f.sea.seaState === x.v ? '' : x.v">{{ x.l }}</button></div></section>
          <section v-else-if="isRiver"><span id="mp-level" class="fs-lab">{{ t('sessionMenu.levelLabel') }}</span>
            <div class="fs-chips" role="group" aria-labelledby="mp-level"><button v-for="x in LEVEL_CHIPS" :key="x.v" type="button" :aria-pressed="f.sea.waterLevel === x.v" @click="f.sea.waterLevel = f.sea.waterLevel === x.v ? '' : x.v">{{ x.l }}</button></div></section>
          <section><span id="mp-sky" class="fs-lab">{{ t('giornate.edit.skyQ') }}</span>
            <div class="fs-chips" role="group" aria-labelledby="mp-sky"><button v-for="x in SKY_CHIPS" :key="x.v" type="button" :aria-pressed="f.weather.condition === x.v" @click="f.weather.condition = f.weather.condition === x.v ? '' : x.v">{{ x.l }}</button></div></section>
          <div class="fs-meas">
            <b id="mp-wt-l">{{ t('giornate.edit.waterQ') }}</b>
            <div class="fs-mrow">
              <button type="button" class="fs-pm m-press" :aria-label="t('giornate.edit.less')" @click="stepWater(-1)"><Minus :size="30" :stroke-width="3" aria-hidden="true" /></button>
              <div class="fs-val"><input id="mp-wt" v-model.number="f.sea.waterTemp" type="number" step="0.5" inputmode="decimal" aria-labelledby="mp-wt-l" placeholder="–" /><span>{{ t('giornate.edit.degrees') }}</span></div>
              <button type="button" class="fs-pm m-press" :aria-label="t('giornate.edit.more')" @click="stepWater(1)"><Plus :size="30" :stroke-width="3" aria-hidden="true" /></button>
            </div>
          </div>
          <ul class="sx-list" role="list"><li><button type="button" class="sx-row m-press" @click="openSection('numbers')">
            <span class="sx-o sx-o-sea" aria-hidden="true"><Gauge :size="24" /></span>
            <span class="sx-rt"><b>{{ t('giornate.edit.numbers') }}</b><span>{{ t('giornate.edit.numbersSub') }}</span></span>
            <ChevronRight :size="22" class="sx-chev" aria-hidden="true" />
          </button></li></ul>
          <p v-if="hasAutoData" class="sx-tip"><HelpCircle :size="22" aria-hidden="true" /><span>{{ t('giornate.edit.estimated') }}</span></p>
        </template>

        <!-- D13: Numeri precisi -->
        <template v-else-if="activeSection === 'numbers'">
          <h2 class="sx-h">{{ t('giornate.numbers.sea') }}</h2>
          <template v-if="isSea">
            <div class="fs-two">
              <label><span class="fs-lab">{{ t('giornate.edit.waveH') }}</span><input id="mp-wh" v-model="f.sea.waveHeight" type="text" inputmode="decimal" class="fs-inp" :placeholder="t('sessionForm.fields.waveHeightPlaceholder')" /></label>
              <label><span class="fs-lab">{{ t('giornate.edit.waveP') }}</span><input id="mp-wp" v-model="f.sea.wavePeriod" type="text" inputmode="decimal" class="fs-inp" :placeholder="t('sessionForm.fields.wavePeriodPlaceholder')" /></label>
            </div>
            <section><span id="mp-tide" class="fs-lab">{{ t('giornate.numbers.tide') }}</span>
              <div class="fs-chips" role="group" aria-labelledby="mp-tide"><button v-for="x in TIDE_CHIPS" :key="x.v" type="button" :aria-pressed="f.sea.tide.state === x.v" @click="f.sea.tide.state = f.sea.tide.state === x.v ? '' : x.v">{{ x.l }}</button></div></section>
            <label><span class="fs-lab">{{ t('giornate.numbers.tideNotes') }}</span><input id="mp-tidenotes" v-model="f.sea.tide.notes" type="text" class="fs-inp" :placeholder="t('sessionForm.fields.tideNotesPlaceholder')" /></label>
          </template>
          <label><span class="fs-lab">{{ t('giornate.numbers.current') }}</span><input id="mp-cur" v-model="f.sea.current" type="text" class="fs-inp" :placeholder="t('sessionForm.fields.currentPlaceholder')" /></label>
          <label><span class="fs-lab">{{ t('giornate.edit.colorQ') }}</span><input id="mp-col" v-model="f.sea.waterColor" type="text" class="fs-inp" :placeholder="t('sessionForm.fields.waterColorPlaceholder')" /></label>
          <section class="sx-card">
            <h2 class="sx-t">{{ t('giornate.edit.riverIf') }}</h2>
            <span id="mp-level2" class="fs-lab">{{ t('giornate.edit.riverWater') }}</span>
            <div class="fs-chips" role="group" aria-labelledby="mp-level2"><button v-for="x in LEVEL_CHIPS" :key="x.v" type="button" :aria-pressed="f.sea.waterLevel === x.v" @click="f.sea.waterLevel = f.sea.waterLevel === x.v ? '' : x.v">{{ x.l }}</button></div>
            <span id="mp-rcur" class="fs-lab">{{ t('giornate.edit.riverRun') }}</span>
            <div class="fs-chips" role="group" aria-labelledby="mp-rcur"><button v-for="x in RIVER_CHIPS" :key="x.v" type="button" :aria-pressed="f.sea.current === x.v" @click="f.sea.current = f.sea.current === x.v ? '' : x.v">{{ x.l }}</button></div>
          </section>
          <h2 class="sx-h">{{ t('giornate.numbers.weather') }}</h2>
          <ul class="sx-list" role="list"><li><button type="button" class="sx-row m-press" @click="windSheet = true">
            <span class="sx-o sx-o-sea" aria-hidden="true"><Compass :size="24" /></span>
            <span class="sx-rt"><b>{{ t('giornate.edit.windFrom') }}</b><span>{{ f.weather.windDirection || t('sessionMenu.windMore') }}</span></span>
            <ChevronRight :size="22" class="sx-chev" aria-hidden="true" />
          </button></li></ul>
          <div class="fs-two">
            <label><span class="fs-lab">{{ t('giornate.edit.windKmh') }}</span><input id="mp-ws" v-model.number="f.weather.windSpeed" type="number" min="0" inputmode="decimal" class="fs-inp" /></label>
            <label><span class="fs-lab">{{ t('giornate.edit.airDeg') }}</span><input id="mp-ta" v-model.number="f.weather.tempAir" type="number" step="0.5" inputmode="decimal" class="fs-inp" /></label>
          </div>
          <label><span class="fs-lab">{{ t('giornate.numbers.pressure') }}</span><span class="fs-inp-ic"><Gauge :size="22" aria-hidden="true" /><input id="mp-pr" v-model.number="f.weather.pressure" type="number" inputmode="numeric" class="fs-inp" placeholder="hPa" /></span></label>
          <label><span class="fs-lab">{{ t('giornate.edit.weatherNotes') }}</span><textarea id="mp-wn" v-model="f.weather.notes" class="fs-inp" rows="3" :placeholder="t('sessionForm.fields.weatherNotesPlaceholder')"></textarea></label>
        </template>

        <!-- D12: Altro sul posto -->
        <template v-else-if="activeSection === 'location'">
          <label><span class="fs-lab">{{ t('giornate.edit.nick') }}</span><span class="fs-inp-ic"><Star :size="22" aria-hidden="true" /><input id="mp-spot" v-model="f.location.spot" type="text" class="fs-inp" :placeholder="t('sessionForm.fields.spotPlaceholder')" /></span></label>
          <label><span class="fs-lab">{{ t('giornate.edit.remember') }}</span><textarea id="mp-locnotes" v-model="f.location.notes" class="fs-inp" rows="4" :placeholder="t('sessionForm.fields.locationNotesPlaceholder')"></textarea></label>
          <ul class="sx-kv">
            <li><span>{{ t('giornate.numbers.region') }}</span><b>{{ f.location.region || '–' }}</b></li>
            <li><span>{{ t('giornate.edit.lat') }}</span><b>{{ f.location.coords.lat ?? '–' }}</b></li>
            <li><span>{{ t('giornate.edit.lng') }}</span><b>{{ f.location.coords.lng ?? '–' }}</b></li>
          </ul>
          <p class="sx-tip"><Lock :size="22" aria-hidden="true" /><span>{{ t('giornate.edit.locked') }}</span></p>
        </template>

        <!-- D14: Appunti -->
        <template v-else-if="activeSection === 'notes'">
          <label><span class="fs-lab">{{ t('giornate.edit.notesQ') }}</span><textarea id="mp-notes" v-model="f.notes" class="fs-inp gs-big" rows="8" :placeholder="t('sessionForm.fields.generalNotesPlaceholder')"></textarea></label>
          <p class="fs-hint">{{ t('giornate.edit.notesSee') }}</p>
        </template>

        <!-- D7: Chi la vede -->
        <template v-else-if="activeSection === 'visibility'">
          <ul class="sx-list" role="radiogroup" :aria-label="t('sessionMenu.visibility')">
            <li v-for="v in VIS" :key="v.id">
              <button type="button" class="sx-row m-press" :class="{ 'gs-sel': f.visibility === v.id }" role="radio" :aria-checked="f.visibility === v.id" @click="f.visibility = v.id">
                <span class="sx-o" :class="v.cls" aria-hidden="true"><component :is="v.icon" :size="24" /></span>
                <span class="sx-rt"><b>{{ v.t }}</b><span>{{ v.s }}</span></span>
                <span class="gs-radio" :class="{ on: f.visibility === v.id }" aria-hidden="true"><Check v-if="f.visibility === v.id" :size="22" :stroke-width="3.2" /></span>
              </button>
            </li>
          </ul>
          <button v-if="f.visibility === 'group'" type="button" class="sx-btn m-press" @click="openSection('groups')"><Users :size="22" aria-hidden="true" /> {{ t('giornate.edit.pickGroups') }}</button>
          <p class="sx-tip"><MapPin :size="22" aria-hidden="true" /><span>{{ t('giornate.edit.precise') }}</span></p>
        </template>

        <!-- D15: Quali gruppi -->
        <template v-else-if="activeSection === 'groups'">
          <ul v-if="groups.length" class="sx-list" role="list">
            <li v-for="g in groups" :key="g._id">
              <label class="sx-row m-press gs-grp">
                <span class="sx-o" aria-hidden="true"><Users :size="24" /></span>
                <span class="sx-rt"><b>{{ g.name }}</b><span v-if="g.members?.length">{{ t('giornate.edit.people', { n: g.members.length }, g.members.length) }}</span></span>
                <input type="checkbox" class="gs-chk" :value="g._id" v-model="f.allowedGroups" />
                <span class="gs-radio" :class="{ on: f.allowedGroups.includes(g._id) }" aria-hidden="true"><Check v-if="f.allowedGroups.includes(g._id)" :size="22" :stroke-width="3.2" /></span>
              </label>
            </li>
          </ul>
          <p v-else class="sx-note">{{ t('sessionForm.fields.noGroups') }}</p>
          <RouterLink to="/groups" class="sx-btn m-press"><Plus :size="22" aria-hidden="true" /> {{ t('giornate.edit.newGroup') }}</RouterLink>
        </template>

        <div class="fs-bar"><div class="fs-bar-in">
          <p v-if="!online" class="fs-hint" role="status">{{ t('sessionMenu.offline') }}</p>
          <p v-else-if="error" class="fs-err" role="alert">{{ t('sessionMenu.saveError') }}</p>
          <button v-if="activeSection === 'groups'" type="button" class="sx-btn sx-btn-main m-press" @click="activeSection = 'visibility'"><Check :size="26" aria-hidden="true" /> {{ t('giornate.edit.okay') }}</button>
          <button v-else type="submit" class="sx-btn sx-btn-main m-press" :disabled="saving || !online">
            <span v-if="saving" class="m-spinner" style="width:20px;height:20px"></span><Check v-else :size="26" aria-hidden="true" /> {{ saving ? t('sessionForm.saving') : t('giornate.edit.save') }}
          </button>
        </div></div>
      </template>

      <!-- D9: Cancello questa giornata? -->
      <AskSheet v-model="askDelete" :title="t('giornate.edit.askDelTitle')" :text="askDelText" :safe="t('giornate.edit.askKeep')" :risky="t('giornate.edit.askDelYes')" @yes="askDelete = false; $emit('delete')" />
      <!-- D18: Esci senza salvare? -->
      <AskSheet v-model="leaveAsk" :title="t('giornate.edit.askLeaveTitle')" :text="t('giornate.edit.askLeaveText')" :safe="t('giornate.edit.askStay')" :risky="t('giornate.edit.askLeave')" :icon="LogOut" @yes="settleLeave(true)" @no="settleLeave(false)" />
    </div>

    <!-- Le 16 direzioni del vento -->
    <BottomSheet v-model="windSheet" :label="t('sessionMenu.windSheetTitle')">
      <div class="fs-sheet">
        <h2>{{ t('sessionMenu.windSheetTitle') }}</h2>
        <div class="fs-chips"><button v-for="w in WIND16" :key="w.v" type="button" :aria-pressed="f.weather.windDirection === w.v" @click="pickWind(f.weather.windDirection === w.v ? '' : w.v)">{{ w.l }} · {{ w.sub }}</button></div>
        <button type="button" class="sx-btn sx-btn-main m-press" @click="windSheet = false">{{ t('sessionMenu.done') }}</button>
      </div>
    </BottomSheet>
    <!-- AZIONI -->
    <div v-if="mode === 'essential'" class="fs-bar">
      <div class="fs-bar-in">
        <p v-if="!online" class="fs-hint" role="status">{{ t('sessionMenu.offline') }}</p>
        <button type="submit" class="sx-btn sx-btn-main m-press" :disabled="saving">
          <span v-if="saving" class="m-spinner" style="width:20px;height:20px"></span><template v-else><Fish :size="26" aria-hidden="true" /></template>
          {{ saving ? t('sessionForm.saving') : (concluded ? t('fishing.where.alreadySave') : t('fishing.where.start')) }}
        </button>
        <button type="button" class="fs-link" :aria-pressed="concluded" @click="concluded = !concluded">{{ concluded ? t('fishing.where.nowInstead') : t('fishing.where.already') }}</button>
      </div>
    </div>
    <div v-else-if="!menuMode" class="form-actions">
      <div v-if="(!online || error)" class="form-status" role="alert" :class="{ off: !online }">
        <template v-if="!online"><WifiOff :size="16" /> {{ t('sessionMenu.offline') }}</template>
        <template v-else><AlertTriangle :size="16" /> {{ t('sessionMenu.saveError') }}
          <button type="button" class="status-retry" :disabled="saving" @click="handleSubmit">{{ t('sessionMenu.retry') }}</button></template>
      </div>
      <div v-if="!menuHome" class="form-actions-inner">
        <button type="button" class="btn btn-ghost" @click="$emit('cancel')">{{ t('common.cancel') }}</button>
        <button type="submit" class="btn btn-primary" :disabled="saving || !online">
          <span v-if="saving" class="m-spinner" style="width:15px;height:15px"></span>
          {{ saving ? t('sessionForm.saving') : (isEdit ? t('sessionForm.submitEdit') : t('sessionForm.submitCreate')) }}
        </button>
      </div>
    </div>

  </form>
</template>

<script setup>
  import { ref, reactive, computed, watch, onMounted, onBeforeUnmount, nextTick } from 'vue'
  import { Search, Globe, Clock, Fish, ChevronRight, ArrowLeft, MapPin, RefreshCw, Trash2, FileText, Waves, Star, Eye, StickyNote, WifiOff, AlertTriangle, Check, Lock, Compass, CloudSun, Sun, Cloud, CloudRain, Wind, CloudFog, Droplet, Droplets, Minus, Plus, HelpCircle, Gauge, Users, Pencil, Camera, LogOut, Calendar, Heart } from 'lucide-vue-next'
  import PageHeader from '../PageHeader.vue'
  import Fishy from '../Fishy.vue'
  import AskSheet from '../giornate/AskSheet.vue'
  const MENU_ICONS = { general: FileText, location: MapPin, rating: Star, waterweather: Waves, visibility: Eye, notes: StickyNote }
  import { useI18n } from 'vue-i18n'
  import ChipGroup from './ChipGroup.vue'
  import StarRating from './StarRating.vue'
  import { useGroupStore } from '../../stores/groups.js'
  import { useAuthStore } from '../../stores/auth.js'
  import { RouterLink, onBeforeRouteLeave } from 'vue-router'
  import { storeToRefs } from 'pinia'
  import LocationPicker from './LocationPicker.vue'
  import PlaceInput from './PlaceInput.vue'
  import api from '../../utils/api.js'
  import { reverseGeocode, geocodeText } from '../../utils/places.js'
  import BottomSheet from '../motion/BottomSheet.vue'
  import { useOnline } from '../../composables/useOnline.js'
  import { useUnsavedGuard } from '../../composables/useUnsavedGuard.js'
  import { waveHeightToSeaState } from '../../utils/sea.js'
  import { sessionMinutes } from '../../utils/sessionTime.js'
  import { useToast } from '../../composables/useToast.js'
  import { confirmDialog } from '../../composables/useConfirm.js'
  import { useFavoritesStore } from '../../stores/favorites.js'
  import '../../assets/weather-simple.css'
  import '../../assets/fishing-simple.css'
  import '../../assets/giornate-simple.css'

  const { t, tm, rt, locale } = useI18n()
  const { toast } = useToast()
  const groupStore = useGroupStore()
  const authStore = useAuthStore()
  const { groups } = storeToRefs(groupStore)
  onMounted(() => groupStore.fetchGroups())

  const props = defineProps({
    initialData: { type: Object, default: null },
    saving: { type: Boolean, default: false },
    error: { type: String, default: '' },
    isEdit: { type: Boolean, default: false },
    // 'essential' = nuova uscita (solo luogo/quando/ambiente/tecnica); 'full' = modifica a sezioni
    mode: { type: String, default: 'full' }
  })
  const emit = defineEmits(['submit', 'cancel', 'delete'])

  // ─── Nuova uscita essenziale e menu «Dati uscita» ─────────────────────────────

  const concluded = ref(false)
  // Dove peschi? (B1)
  const favorites = useFavoritesStore()
  const placeSource = ref('here')          // 'here' (il telefono), 'mine' (un posto salvato), 'other' (scritto o sulla mappa)
  const mineOpen = ref(false), otherOpen = ref(false), whenOpen = ref(false)
  const whereInput = ref(null)
  const hasPlace = computed(() => !!f.value.location.name?.trim())
  const whenSummary = computed(() => {
    const today = new Date().toISOString().slice(0, 10)
    const day = !f.value.date || String(f.value.date).slice(0, 10) === today ? t('fishing.where.whenNow') : new Date(f.value.date).toLocaleDateString('it-IT', { day: 'numeric', month: 'long' })
    return f.value.startTime ? `${day} · ${t('fishing.where.whenFrom', { time: f.value.startTime.replace(/^0/, '') })}` : day
  })
  function pickMine(p) {
    placeSource.value = 'mine'
    f.value.location.name = p.name
    applyPlace({ name: p.name, lat: p.lat, lng: p.lon ?? p.lng }, true)
    mineOpen.value = false
  }
  // Bozza della nuova uscita sul telefono: se si torna indietro o si chiude l'app, luogo e scelte restano
  const NEW_DRAFT = 'fl-new-session-draft'
  const ESS_KEYS = ['location', 'waterType', 'technique', 'date', 'startTime']
  function essDraftSave() {
    try {
      const o = {}; for (const k of ESS_KEYS) o[k] = f.value[k]
      if (!o.location?.name && !o.waterType && !o.technique) { localStorage.removeItem(NEW_DRAFT); return }
      localStorage.setItem(NEW_DRAFT, JSON.stringify({ at: Date.now(), o, placeSource: placeSource.value }))
    } catch { /* niente spazio */ }
  }
  function essDraftLoad() {
    try {
      const r = JSON.parse(localStorage.getItem(NEW_DRAFT) || 'null')
      if (!r || Date.now() - r.at > 24 * 3600 * 1000) return
      const { location, waterType, technique } = r.o
      if (location?.name) { f.value.location = { ...f.value.location, ...location, coords: { ...f.value.location.coords, ...(location.coords || {}) } }; skipNameGeocode = true; if (location.coords?.lat) appliedKey = `${location.coords.lat},${location.coords.lng}` }
      if (waterType) f.value.waterType = waterType
      if (technique) f.value.technique = technique
      placeSource.value = r.placeSource || 'other'
    } catch { /* bozza illeggibile */ }
  }
  // Nuova uscita: l'ora di inizio parte da adesso (modificabile)
  onMounted(() => {
    if (props.mode === 'essential' && !f.value.startTime) {
      const d = new Date()
      f.value.startTime = `${String(d.getHours()).padStart(2, '0')}:${String(d.getMinutes()).padStart(2, '0')}`
    }
  })
  onMounted(() => {
    if (props.mode !== 'essential') return
    essDraftLoad()
    if (!f.value.waterType) f.value.waterType = 'mare'   // come nel disegno: l'ultima scelta, altrimenti Mare
    watch(() => [f.value.location, f.value.waterType, f.value.technique, placeSource.value], essDraftSave, { deep: true })
    // Se il telefono ha già il permesso della posizione, «Sei qui» si compila da solo
    if (!hasPlace.value && navigator.permissions?.query) navigator.permissions.query({ name: 'geolocation' }).then(r => { if (r.state === 'granted' && !hasPlace.value) autoFillWeatherAndSea() }).catch(() => {})
  })
  const activeSection = ref(null)
  const menuMode = computed(() => props.isEdit && props.mode !== 'essential')
  // Elenco principale di «Dati uscita»: nessuna barra di salvataggio, si salva dentro ogni sezione
  const menuHome = computed(() => menuMode.value && !activeSection.value)

  const online = useOnline()
  const visSheet = ref(false)

  // Da md: elenco a sinistra e pagina a destra (sempre una voce aperta)
  const isDesktop = ref(false)
  let mq = null
  const onMq = () => { isDesktop.value = !!mq?.matches }
  onMounted(() => {
    if (typeof window === 'undefined' || !window.matchMedia) return
    mq = window.matchMedia('(min-width: 768px)')
    onMq()
    mq.addEventListener?.('change', onMq)
  })
  onBeforeUnmount(() => mq?.removeEventListener?.('change', onMq))

  function openSection(id) {
    activeSection.value = id
    showErr.value = false
    nextTick(() => window.scrollTo({ top: 0 }))
  }
  const PARENT = { numbers: 'seaweather', groups: 'visibility' }
  const nextDay = computed(() => !!f.value.endDate && f.value.endDate > f.value.date)
  function setNextDay(on) {
    if (!on) { f.value.endDate = ''; return }
    const d = new Date(`${f.value.date || new Date().toISOString().slice(0, 10)}T12:00:00`)
    d.setDate(d.getDate() + 1)
    f.value.endDate = d.toISOString().slice(0, 10)
  }
  function stepWater(d) { const v = Number(f.value.sea.waterTemp); f.value.sea.waterTemp = Math.round(((Number.isFinite(v) ? v : 12) + d) * 2) / 2 }
  const placeInput = ref(null)
  const askDelete = ref(false)
  const askDelText = computed(() => {
    const nf = f.value.catches?.length || 0, np = mediaCount.value
    const parts = []
    if (nf) parts.push(t('giornate.edit.askDelFish', { n: nf }, nf))
    if (np) parts.push(t('giornate.edit.askDelPhotos', { n: np }, np))
    return parts.length ? t('giornate.edit.askDelText', { things: parts.join(` ${t('giornate.edit.and')} `) }) : t('giornate.edit.askDelNone')
  })
  const mediaCount = computed(() => (f.value.media?.length || 0) + (f.value.catches || []).reduce((n, c) => n + (c.media?.length || 0), 0))
  // «Esci senza salvare?» (D18): la risposta arriva dal foglio
  const leaveAsk = ref(false)
  let leaveResolve = null
  function askLeave() { leaveAsk.value = true; return new Promise(r => { leaveResolve = r }) }
  function settleLeave(ok) { leaveAsk.value = false; const r = leaveResolve; leaveResolve = null; if (r) r(ok) }
  const VIS = computed(() => [
    { id: 'private', icon: Lock, cls: 'sx-o-sun', t: t('sessionForm.visibility.private'), s: t('session.ongoing.visPrivateHint') },
    { id: 'group', icon: Users, cls: '', t: t('sessionForm.visibility.group'), s: t('giornate.edit.pickWhich') },
    { id: 'users', icon: Eye, cls: 'sx-o-sea', t: t('sessionForm.visibility.users'), s: t('session.ongoing.visUsersHint') }
  ])
  const pageTitle = computed(() => ({
    general: t('giornate.edit.whenWhere'), rating: t('giornate.edit.howWent'), seaweather: t('giornate.edit.seaWeather'), numbers: t('giornate.edit.numbers'), location: t('giornate.edit.otherPlace'),
    notes: t('giornate.edit.notes'), visibility: t('giornate.edit.whoSees'), groups: t('giornate.edit.whichGroups')
  }[activeSection.value] || t('giornate.edit.title')))
  const pageSub = computed(() => ({
    seaweather: t('giornate.edit.seaWeatherSub'), numbers: t('giornate.edit.numbersHead'), location: t('giornate.edit.otherPlaceSub'), notes: t('giornate.edit.notesSub'), visibility: t('giornate.edit.whoSeesSub'), groups: t('giornate.edit.whichGroupsSub')
  }[activeSection.value] ?? (activeSection.value ? '' : headSub.value)))
  const rowsMain = computed(() => {
    const day = f.value.date ? new Date(`${f.value.date}T12:00:00`).toLocaleDateString('it-IT', { day: 'numeric', month: 'long' }) : ''
    const when = [day, f.value.startTime ? t('giornate.edit.fromTime', { time: f.value.startTime.replace(/^0/, '') }) : '', f.value.location.name].filter(Boolean).join(', ')
    const n = f.value.catches?.length || 0
    return [
      { id: 'general', icon: Calendar, cls: '', title: t('giornate.edit.whenWhere'), sub: when || t('sessionForm.menu.toAdd'), done: !!f.value.date && !!f.value.location.name },
      { id: 'fish', icon: Fish, cls: 'sx-o-sea', title: t('giornate.edit.fish'), sub: t('giornate.list.fish', { n }, n), done: n > 0, to: f.value._id ? `/session/${f.value._id}#section-catches` : null },
      { id: 'rating', icon: Star, cls: 'sx-o-sun', title: t('giornate.edit.howWent'), sub: f.value.rating > 0 ? ratingWords.value[f.value.rating - 1] : t('giornate.edit.notSaid'), done: f.value.rating > 0 }
    ]
  })
  const rowsMore = computed(() => {
    const hasObj = o => Object.values(o || {}).some(v => v && typeof v === 'object' ? hasObj(v) : (v !== '' && v !== null && v !== undefined && v !== 0))
    const dm = f.value.media?.length || 0
    return [
      { id: 'seaweather', icon: Waves, cls: 'sx-o-sea', title: t('giornate.edit.seaWeather'), sub: hasObj(f.value.sea) || hasObj(f.value.weather) ? t('giornate.edit.auto') : t('giornate.edit.nothingYet'), done: hasObj(f.value.sea) || hasObj(f.value.weather) },
      { id: 'location', icon: MapPin, cls: '', title: t('giornate.edit.otherPlace'), sub: f.value.location.spot || f.value.location.notes ? [f.value.location.spot, f.value.location.notes].filter(Boolean).join(', ') : t('giornate.edit.otherPlaceSub'), done: !!(f.value.location.spot || f.value.location.notes) },
      { id: 'media', icon: Camera, cls: 'sx-o-sun', title: t('giornate.photo.title'), sub: dm ? t('giornate.edit.ofDay', { n: dm }) : t('giornate.edit.nothingYet'), done: dm > 0, to: f.value._id ? `/session/${f.value._id}?foto=1` : null },
      { id: 'notes', icon: FileText, cls: '', title: t('giornate.edit.notes'), sub: f.value.notes ? f.value.notes.slice(0, 40) : t('giornate.edit.nothingYet'), done: !!f.value.notes },
      { id: 'visibility', icon: Lock, cls: 'sx-o-sun', title: t('giornate.edit.whoSees'), sub: t(`sessionForm.visibility.${f.value.visibility || 'private'}`), done: true }
    ]
  })

  // ─── Costanti ─────────────────────────────────────────────────────────────────

  const TECHNIQUES = [
    { v: 'surfcasting', l: 'Surfcasting' }, { v: 'feeder', l: 'Feeder' },
    { v: 'spinning', l: 'Spinning' }, { v: 'bolentino', l: 'Bolentino' },
    { v: 'mosca', l: 'Mosca' }, { v: 'altro', l: 'Altro' }
  ]
  const WATER_TYPES = [
    { v: 'mare', l: 'Mare' },
    { v: 'fiume', l: 'Fiume' },
    { v: 'lago', l: 'Lago' },
    { v: 'altro', l: 'Altro' },
  ]
  const SEA_STATES = [
    { v: 'piatto', l: 'Piatto' },
    { v: 'poco_mosso', l: 'Poco mosso' },
    { v: 'mosso', l: 'Mosso' },
    { v: 'molto_mosso', l: 'Molto mosso' },
    { v: 'agitato', l: 'Agitato' },
  ]
  const WATER_LEVELS = [
    { v: 'piena', l: 'In piena' },
    { v: 'normale', l: 'Normale' },
    { v: 'magra', l: 'In magra' },
  ]
  const RIVER_CURRENTS = ['🌀 Lenta', '➡️ Moderata', '💨 Sostenuta', '🌊 Forte', '⚡ Molto forte']
  const TIDE_STATES = [
    { v: 'crescente', l: 'Crescente' },
    { v: 'calante', l: 'Calante' },
    { v: 'alta', l: 'Alta' },
    { v: 'bassa', l: 'Bassa' },
  ]
  const WIND_DIRS = [
    'Tramontana (N)', 'Greco-Tramontana (NNE)', 'Grecale (NE)', 'Greco-Levante (ENE)',
    'Levante (E)', 'Scirocco-Levante (ESE)', 'Scirocco (SE)', 'Ostro-Scirocco (SSE)',
    'Ostro (S)', 'Ostro-Libeccio (SSW)', 'Libeccio (SW)', 'Ponente-Libeccio (WSW)',
    'Ponente (W)', 'Maestrale-Ponente (WNW)', 'Maestrale (NW)', 'Tramontana-Maestrale (NNW)',
  ]
  const WEATHER = [
    { v: 'sole', l: 'Sole' }, { v: 'nuvoloso', l: 'Nuvoloso' },
    { v: 'coperto', l: 'Coperto' }, { v: 'pioggia', l: 'Pioggia' },
    { v: 'vento', l: 'Vento' }, { v: 'nebbia', l: 'Nebbia' }
  ]

  // Chip dell'elenco «Modifica uscita»: etichette senza emoji, i valori salvati restano quelli di sempre
  const WATER_CHIPS = [
    { v: 'mare', l: 'Mare', icon: Waves }, { v: 'fiume', l: 'Fiume', icon: Waves },
    { v: 'lago', l: 'Lago', icon: Droplet }, { v: 'altro', l: 'Altro', icon: Droplets }
  ]
  const SEA_CHIPS = SEA_STATES.map(s => ({ v: s.v, l: s.l.replace(/^\P{L}+/u, '') }))
  const TIDE_CHIPS = TIDE_STATES.map(s => ({ v: s.v, l: s.l.replace(/^\P{L}+/u, '') }))
  const LEVEL_CHIPS = WATER_LEVELS.map(s => ({ v: s.v, l: s.l.replace(/^\P{L}+/u, '') }))
  const RIVER_CHIPS = RIVER_CURRENTS.map(c => ({ v: c, l: c.replace(/^\P{L}+/u, '') }))
  const SKY_ICONS = { sole: Sun, nuvoloso: CloudSun, coperto: Cloud, pioggia: CloudRain, vento: Wind, nebbia: CloudFog }
  const SKY_CHIPS = WEATHER.map(c => ({ v: c.v, l: c.l.replace(/^\P{L}+/u, ''), icon: SKY_ICONS[c.v] }))
  // 16 direzioni (valori salvati invariati). Le 8 principali sono chip, le altre stanno nel foglio «Più precisa».
  const WIND_CODES = { N: 'N', NNE: 'NNE', NE: 'NE', ENE: 'ENE', E: 'E', ESE: 'ESE', SE: 'SE', SSE: 'SSE', S: 'S', SSW: 'SSO', SW: 'SO', WSW: 'OSO', W: 'O', WNW: 'ONO', NW: 'NO', NNW: 'NNO' }
  const WIND16 = WIND_DIRS.map(v => {
    const m = /^(.*) \((\w+)\)$/.exec(v)
    return { v, l: m[1], sub: WIND_CODES[m[2]], main: m[2].length < 3 }
  })
  const WIND8 = WIND16.filter(w => w.main)
  const windIsIntermediate = computed(() => !!f.value.weather.windDirection && !WIND8.some(w => w.v === f.value.weather.windDirection))
  const windSheet = ref(false)
  function pickWind(v) { f.value.weather.windDirection = v; if (v) windSheet.value = false }

  // ─── Pagine, errori e testata ───
  const showErr = ref(false)
  const errDate = computed(() => showErr.value && !f.value.date)
  const errPlace = computed(() => showErr.value && !f.value.location.name?.trim())
  // Senza data di fine una fine più presto dell'inizio è una pescata notturna (22:10 → 01:30): valida.
  // Con una data di fine esplicita (uscite di più giorni) l'errore scatta solo se la fine data/ora
  // è davvero precedente all'inizio. Nessun limite di durata.
  const toMin = s => { const m = /^(\d{1,2}):(\d{2})/.exec(s || ''); return m ? Number(m[1]) * 60 + Number(m[2]) : null }
  const endBeforeStart = computed(() => {
    const { date, endDate } = f.value
    if (!date || !endDate) return false
    if (endDate < date) return true
    if (endDate > date) return false
    const a = toMin(f.value.startTime), b = toMin(f.value.endTime)
    return a != null && b != null && b < a
  })
  const durationHint = computed(() => {
    const mins = sessionMinutes({ ...f.value, endDate: endBeforeStart.value ? '' : f.value.endDate })
    if (mins == null || mins < 1440) return ''
    const d = Math.floor(mins / 1440), h = Math.floor((mins % 1440) / 60)
    return t('sessionMenu.durationDays', { days: d, hours: h })
  })
  const ratingWords = computed(() => tm('sessionMenu.ratingWords').map(m => rt(m)))
  const headSub = computed(() => {
    const place = f.value.location?.name?.trim()
    const d = f.value.date ? new Date(`${f.value.date}T12:00:00`) : null
    const date = d && !isNaN(d) ? d.toLocaleDateString(locale.value, { day: 'numeric', month: 'short', year: 'numeric' }) : ''
    return [place, date].filter(Boolean).join(' · ')
  })
  // Acqua e meteo: il selettore scorre al gruppo e segue lo scroll
  const wwTab = ref('water')
  const waterGroup = ref(null), weatherGroup = ref(null)
  function jumpTo(which) {
    wwTab.value = which
    const el = which === 'water' ? waterGroup.value : weatherGroup.value
    const reduce = window.matchMedia?.('(prefers-reduced-motion: reduce)').matches || document.documentElement.dataset.motion === 'reduce'
    el?.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' })
  }
  function onScrollWW() {
    if (activeSection.value !== 'waterweather' || !weatherGroup.value) return
    wwTab.value = weatherGroup.value.getBoundingClientRect().top < window.innerHeight * 0.4 ? 'weather' : 'water'
  }
  onMounted(() => window.addEventListener('scroll', onScrollWW, { passive: true }))
  onBeforeUnmount(() => window.removeEventListener('scroll', onScrollWW))
  watch(activeSection, () => { wwTab.value = 'water' })

  // ─── Tipo d'acqua ─────────────────────────────────────────────────────────────

  const isSea = computed(() => !f.value.waterType || f.value.waterType === 'mare')
  const isRiver = computed(() => f.value.waterType === 'fiume')
  const isOther = computed(() => f.value.waterType === 'altro')

  const waterSectionTitle = computed(() => ({
    mare: t('sessionForm.waterSection.sea'),
    fiume: t('sessionForm.waterSection.river'),
    lago: t('sessionForm.waterSection.lake'),
    altro: t('sessionForm.waterSection.other'),
  }[f.value.waterType] || t('sessionForm.waterSection.sea')))

  // ─── Form data ────────────────────────────────────────────────────────────────

  const defaultForm = () => ({
    title: '', date: new Date().toISOString().split('T')[0],
    startTime: '', endDate: '', endTime: '', technique: '', waterType: '', rating: 0,
    location: { name: '', spot: '', region: '', municipality: '', province: '', country: '', coords: { lat: null, lng: null }, notes: '' },
    sea: { seaState: '', waveHeight: '', wavePeriod: '', current: '', waterLevel: '', waterColor: '', waterTemp: null, tide: { state: '', notes: '' } },
    weather: { condition: '', windDirection: '', windSpeed: null, tempAir: null, pressure: null, notes: '' },
    catches: [], notes: '', visibility: defaultVisibility(), allowedGroups: []
  })

  function defaultVisibility() {
    const pref = authStore.user?.defaultVisibility
    return ['private', 'users', 'group'].includes(pref) ? pref : 'private'
  }

  const f = ref(defaultForm())

  // ─── Sezioni obbligatorie ─────────────────────────────────────────────────────

  function canLeaveSection(id) {
    if (id === 'base') return !!f.value.date
    if (id === 'location') return !!f.value.location.name
    return true
  }

  // Messaggio spiegato per ogni sezione che non si può ancora chiudere,
  // mostrato via toast quando l'utente prova a farlo comunque.
  const SECTION_BLOCKED_MSG = {
    base: () => t('sessionForm.blocked.base'),
    location: () => t('sessionForm.blocked.location')
  }

  // ─── Auto-fill state ──────────────────────────────────────────────────────────

  const gpsLoading = ref(false)
  const autoFilling = ref(false)
  const geocodeMsg = ref('')
  const autoFillMsg = ref(null)
  const autofillDone = ref(false)
  // già compilato (in questa sessione di modifica o salvato in precedenza): l'azione diventa «Ricalcola»
  const hasAutoData = computed(() => autofillDone.value || f.value.weather?.windSpeed != null || f.value.weather?.tempAir != null || !!f.value.weather?.condition)
  let geocodeTimer = null

  const canAutoFill = computed(() => !!f.value.date)

  // ─── Helpers ──────────────────────────────────────────────────────────────────

  function degToWindName(deg) {
    if (deg == null) return ''
    const dirs = [
      'Tramontana (N)', 'Greco-Tramontana (NNE)', 'Grecale (NE)', 'Greco-Levante (ENE)',
      'Levante (E)', 'Scirocco-Levante (ESE)', 'Scirocco (SE)', 'Ostro-Scirocco (SSE)',
      'Ostro (S)', 'Ostro-Libeccio (SSW)', 'Libeccio (SW)', 'Ponente-Libeccio (WSW)',
      'Ponente (W)', 'Maestrale-Ponente (WNW)', 'Maestrale (NW)', 'Tramontana-Maestrale (NNW)',
    ]
    return dirs[Math.round(deg / 22.5) % 16]
  }

  // ─── GPS ──────────────────────────────────────────────────────────────────────

  function detectGPS() {
    return new Promise(resolve => {
      if (!navigator.geolocation) {
        geocodeMsg.value = t('sessionForm.autoFill.gpsUnsupported')
        resolve(false)
        return
      }
      gpsLoading.value = true
      geocodeMsg.value = ''
      navigator.geolocation.getCurrentPosition(
        pos => {
          f.value.location.coords.lat = parseFloat(pos.coords.latitude.toFixed(6))
          f.value.location.coords.lng = parseFloat(pos.coords.longitude.toFixed(6))
          forceNameNext = true; appliedKey = ''
          gpsLoading.value = false
          resolve(true)
        },
        err => {
          gpsLoading.value = false
          geocodeMsg.value = t('sessionForm.autoFill.gpsFailed')
          console.warn('GPS error', err)
          resolve(false)
        },
        { timeout: 10000, enableHighAccuracy: true }
      )
    })
  }

  // ─── Luogo (Google, vedi utils/places.js) ─────────────────────────────────────
  // Nome, regione e coordinate si calcolano sempre insieme dallo stesso luogo, così non
  // possono contraddirsi. Regione e coordinate nel form non si digitano: arrivano dal luogo.

  let skipNameGeocode = false
  let appliedKey = ''
  let forceNameNext = false

  function applyPlace(p, overwriteName = false) {
    if (!p) return
    skipNameGeocode = true
    appliedKey = `${p.lat},${p.lng}`
    if (overwriteName && p.name) f.value.location.name = p.name
    f.value.location.region = p.region || p.province || p.country || ''
    // Zone per le classifiche locali, sempre allineate al luogo scelto.
    f.value.location.municipality = p.municipality || p.city || ''
    f.value.location.province = p.province || ''
    f.value.location.country = p.country || ''
    if (p.lat != null && p.lng != null) {
      f.value.location.coords.lat = parseFloat(Number(p.lat).toFixed(6))
      f.value.location.coords.lng = parseFloat(Number(p.lng).toFixed(6))
    }
    geocodeMsg.value = ''
  }

  watch(
    () => [f.value.location.coords.lat, f.value.location.coords.lng],
    ([lat, lng]) => {
      clearTimeout(geocodeTimer)
      if (!lat || !lng) return
      if (appliedKey === `${lat},${lng}`) return   // già calcolati dal luogo scelto
      geocodeTimer = setTimeout(async () => {
        geocodeMsg.value = t('sessionForm.autoFill.geocoding')
        const result = await reverseGeocode(lat, lng)
        if (!result) { geocodeMsg.value = ''; return }
        appliedKey = `${lat},${lng}`
        skipNameGeocode = true
        if (!f.value.location.name || forceNameNext) f.value.location.name = result.name
        forceNameNext = false
        f.value.location.region = result.region || result.province || result.country || ''
        f.value.location.municipality = result.municipality || result.city || ''
        f.value.location.province = result.province || ''
        f.value.location.country = result.country || ''
        geocodeMsg.value = result.name ? t('sessionForm.autoFill.geocodeFound', { name: result.name }) : ''
      }, 400)
    }
  )

  // Nome scritto a mano senza scegliere un suggerimento: coordinate e regione dal Geocoding.
  let nameGeocodeTimer = null
  let nameGeocodePending = false
  async function geocodeName(name) {
    const r = await geocodeText(name)
    if (!r) return
    applyPlace(r)
  }
  watch(
    () => f.value.location.name,
    (name) => {
      clearTimeout(nameGeocodeTimer)
      if (skipNameGeocode) { skipNameGeocode = false; return }
      if (!name || name.trim().length < 3) return
      nameGeocodePending = true
      nameGeocodeTimer = setTimeout(async () => {
        nameGeocodePending = false
        geocodeMsg.value = t('sessionForm.autoFill.geocoding')
        await geocodeName(name)
        geocodeMsg.value = ''
      }, 900)
    }
  )

  // ─── Weather + Marine auto-fill ───────────────────────────────────────────────

  // Se il luogo è stato appena cambiato, le coordinate vanno aggiornate prima di ricalcolare.
  async function flushNameGeocode() {
    if (!nameGeocodePending) return
    clearTimeout(nameGeocodeTimer)
    nameGeocodePending = false
    const name = f.value.location.name
    if (!name || name.trim().length < 3) return
    geocodeMsg.value = t('sessionForm.autoFill.geocoding')
    await geocodeName(name)
    geocodeMsg.value = ''
  }

  // Compila (o ricalcola) meteo e condizioni acqua con i valori correnti di luogo, data e ora.
  async function autoFillWeatherAndSea() {
    const date = f.value.date
    autoFillMsg.value = null
    if (!date) { autoFillMsg.value = { type: 'error', text: t('sessionForm.autoFill.warning') }; return }

    await flushNameGeocode()
    if (!f.value.location.coords.lat || !f.value.location.coords.lng) {
      await detectGPS()
    }

    const { lat, lng } = f.value.location.coords
    if (!lat || !lng) { autoFillMsg.value = { type: 'error', text: t('sessionForm.autoFill.noPlace') }; return }

    autoFilling.value = true

    try {
      const isSaltwater = f.value.waterType === 'mare'
      const hour = Math.min(23, Math.max(0, parseInt(String(f.value.startTime || '12').split(':')[0], 10) || 12))
      // Meteo da Google (server), mare e ripiego da Open-Meteo: /api/weather/day
      const { data: w } = await api.get('/weather/day', { params: { lat, lng, date, hour, marine: isSaltwater ? 1 : 0 } })

      const filled = []

      if (w.condition != null) { f.value.weather.condition = w.condition; filled.push(t('sessionForm.autoFill.filledFields.condition')) }
      if (w.tempAir != null) { f.value.weather.tempAir = w.tempAir; filled.push(t('sessionForm.autoFill.filledFields.temperature')) }
      if (w.windSpeed != null) { f.value.weather.windSpeed = Math.round(w.windSpeed); filled.push(t('sessionForm.autoFill.filledFields.wind')) }
      if (w.windDeg != null) { f.value.weather.windDirection = degToWindName(w.windDeg); filled.push(t('sessionForm.autoFill.filledFields.windDirection')) }
      if (w.pressure != null) { f.value.weather.pressure = Math.round(w.pressure); filled.push(t('sessionForm.autoFill.filledFields.pressure')) }

      if (isSaltwater && w.waveHeight != null) {
        f.value.sea.seaState = waveHeightToSeaState(w.waveHeight)
        f.value.sea.waveHeight = `${w.waveHeight.toFixed(1)}m`
        filled.push(t('sessionForm.autoFill.filledFields.seaState'), t('sessionForm.autoFill.filledFields.waveHeight'))
      }
      if (isSaltwater && w.wavePeriod != null) {
        f.value.sea.wavePeriod = `${Math.round(w.wavePeriod)}s`
        filled.push(t('sessionForm.autoFill.filledFields.wavePeriod'))
      }

      autoFillMsg.value = filled.length
        ? { type: 'success', text: t('sessionForm.autoFill.success', { fields: filled.join(', ') }) }
        : { type: 'warn', text: t('sessionForm.autoFill.noData') }

      if (filled.length) autofillDone.value = true
      // Dal menu principale non c'è una sezione dove salvare: i dati compilati si salvano subito
      if (filled.length && menuHome.value) handleSubmit()

    } catch (err) {
      autoFillMsg.value = { type: 'error', text: navigator.onLine === false ? t('sessionForm.autoFill.offline') : t('sessionForm.autoFill.error') }
      console.error('autoFill error', err)
    } finally {
      autoFilling.value = false
    }
  }

  // ─── Form init ────────────────────────────────────────────────────────────────

  watch(() => props.initialData, data => {
    if (!data) return
    const d = JSON.parse(JSON.stringify(data))
    const def = defaultForm()
    if (d.date) d.date = d.date.split('T')[0]
    d.endDate = d.endDate ? String(d.endDate).split('T')[0] : ''
    d.location = { ...def.location, ...d.location, coords: { lat: null, lng: null, ...(d.location?.coords || {}) } }
    d.sea = { ...def.sea, ...d.sea, tide: { state: '', notes: '', ...(d.sea?.tide || {}) } }
    d.weather = { ...def.weather, ...d.weather }
    f.value = { ...def, ...d }
    // Dati appena caricati: non devono far partire geocoding/ricalcoli automatici
    // (cambierebbero il form e farebbero comparire «Uscire senza salvare?» senza modifiche).
    const { lat, lng } = f.value.location.coords
    if (lat && lng) appliedKey = `${lat},${lng}`
    if (f.value.location.name) skipNameGeocode = true
  }, { immediate: true })

  const essErr = ref({ where: false, date: false })
  watch(() => f.value.location.name, v => { if (v?.trim()) essErr.value.where = false })
  watch(() => f.value.date, v => { if (v) essErr.value.date = false })

  // «Uscire senza salvare?»: confronto con lo stato di partenza (si ferma al primo submit)
  const formSnap = () => JSON.stringify(f.value)
  const baseSnap = ref('')
  // Ultimo stato salvato: serve a scartare le modifiche di una sezione quando si esce senza salvare
  let savedSnap = ''
  let sectionSavePending = false

  // Uscita da una sezione verso il menu: con modifiche non salvate chiede conferma e poi le scarta
  async function leaveSection(target = null) {
    if (isDirty()) {
      const ok = await askLeave()
      if (!ok) return
      const prev = f.value.location
      const restored = JSON.parse(savedSnap || baseSnap.value)
      // il ripristino non deve far partire geocoding automatici
      const { lat, lng } = restored.location.coords
      if (lat && lng) appliedKey = `${lat},${lng}`
      if (restored.location.name !== prev.name) skipNameGeocode = true
      f.value = restored
      nextTick(() => { baseSnap.value = formSnap() })
    }
    if (target) { openSection(target); return }
    showErr.value = false
    activeSection.value = PARENT[activeSection.value] || null
  }

  // Salvataggio di una sezione riuscito: si torna al menu
  watch(() => props.saving, (now, was) => {
    if (!was || now || !sectionSavePending) return
    sectionSavePending = false
    if (props.error) return
    savedSnap = baseSnap.value
    if (activeSection.value) activeSection.value = null
  })
  // Dentro una sezione, «indietro» (freccia o gesto) torna al menu dell'uscita invece di uscire dalla pagina
  onBeforeRouteLeave(() => {
    if (menuMode.value && activeSection.value) { leaveSection(); return false }
    return true
  })
  // Con il menu a sezioni si salva dentro ogni sezione: l'avviso vale solo per la nuova uscita
  // e per la chiusura della scheda; uscire da una sezione è gestito da leaveSection.
  const isDirty = () => baseSnap.value !== '' && formSnap() !== baseSnap.value
  useUnsavedGuard(() => isDirty() && (!menuMode.value || !!activeSection.value))
  onMounted(() => nextTick(() => { baseSnap.value = formSnap(); savedSnap = baseSnap.value }))
  // Dopo un salvataggio dal menu l'uscita viene riletta dal server: il nuovo stato diventa la base
  watch(() => props.initialData, () => nextTick(() => { if (baseSnap.value !== '' && !props.error) { baseSnap.value = formSnap(); savedSnap = baseSnap.value } }))
  // Foglio visibilità: alla chiusura salva se è cambiato qualcosa
  watch(visSheet, open => { if (!open && menuMode.value && isDirty()) handleSubmit() })
  // Se il salvataggio fallisce i dati restano e l'uscita torna a chiedere conferma
  watch(() => props.error, e => { if (e) { baseSnap.value = JSON.stringify(defaultForm()) + '#' } })

  function handleSubmit() {
    // Campo obbligatorio vuoto: apre la sezione e porta lì l'utente, con
    // messaggio chiaro (altrimenti il browser non può evidenziare un campo
    // nascosto in una sezione chiusa e l'invio sembra non fare nulla).
    if (props.mode === 'essential') {
      essErr.value = { where: !f.value.location.name?.trim(), date: !f.value.date }
      if (essErr.value.where || essErr.value.date) {
        nextTick(() => document.getElementById(essErr.value.where ? 'ess-where' : 'ess-date')?.focus())
        return
      }
    }
    if (menuMode.value) {
      showErr.value = true
      const bad = !f.value.date || endBeforeStart.value || !f.value.location.name?.trim() ? 'general' : null
      if (bad) {
        if (activeSection.value !== bad) openSection(bad)
        showErr.value = true
        nextTick(() => document.querySelector('.menu-page [aria-invalid="true"]')?.focus())
        return
      }
    }
    for (const id of ['base', 'location']) {
      if (!canLeaveSection(id)) {
        toast(SECTION_BLOCKED_MSG[id](), { type: 'warning' })
        nextTick(() => document.querySelector('.field-missing')?.focus())
        return
      }
    }
    const payload = JSON.parse(JSON.stringify(f.value))
    if (!payload.location.coords?.lat && !payload.location.coords?.lng) delete payload.location.coords
    if (payload.visibility !== 'group') payload.allowedGroups = []
    // Data di fine: solo se indicata e non è il giorno di inizio; vuota = si cancella quella salvata
    payload.endDate = payload.endDate && payload.endDate > payload.date ? payload.endDate : null
    baseSnap.value = formSnap()
    sectionSavePending = menuMode.value
    if (props.mode === 'essential') { try { localStorage.removeItem(NEW_DRAFT) } catch { /* niente */ } }
    emit('submit', payload, undefined, { concluded: props.mode === 'essential' && concluded.value, inPlace: menuMode.value })
  }
</script>
<style scoped>

  .session-form {
    max-width: 920px;
    padding-bottom: 4.5rem;
  }

  .session-form { counter-reset: sec; }

  .required-badge {
    color: var(--danger, #f05050);
    font-size: 1rem;
    font-weight: 700;
    line-height: 1;
    order: 3;
    margin-left: .5rem;
  }

  .required-mark {
    color: var(--text-muted, #6b8fa8);
    font-weight: 700;
  }

  .field-missing {
    border-color: var(--danger, #f05050) !important;
  }

  .star-row {
    display: flex;
    gap: .15rem;
  }

  .star-btn {
    background: none;
    border: none;
    color: var(--border-light);
    cursor: pointer;
    font-size: 1.65rem;
    line-height: 1;
    padding: .05rem;
    transition: color var(--t), transform var(--t);
  }

  .star-btn:hover,
  .star-btn.active {
    color: var(--sand);
  }

  .star-btn:hover {
    transform: scale(1.15);
  }

  .form-actions {
    background: var(--ink);
    border-top: 1px solid var(--border);
    bottom: 0;
    left: 0;
    padding-bottom: env(safe-area-inset-bottom);
    padding-left: env(safe-area-inset-left);
    padding-right: env(safe-area-inset-right);
    position: fixed;
    right: 0;
    z-index: 160;
  }

  @media (max-width: 767.98px) {
    /* la barra azioni resta fissa e copre il fondo dello schermo: senza
       questo spazio l'ultimo contenuto (es. le card di suggerimento
       specie) resta permanentemente nascosto dietro di essa, non basta
       scrollare. */
    .session-form {
      padding-bottom: calc(env(safe-area-inset-bottom) + 7.5rem);
    }}

  .menu-group { display: flex; flex-direction: column; gap: 10px; margin-top: 18px; }
  .menu-group-title { font-size: 0.882rem; font-weight: 700; letter-spacing: .06em; text-transform: uppercase; color: var(--text-muted); margin: 0 2px; }
  .menu-status.fl-mono { font-size: 0.882rem; }
  .menu-row:focus-visible, .vis-opt:focus-visible, .status-retry:focus-visible { outline: 2px solid rgb(var(--color-ocean-text)); outline-offset: 2px; }
  .vis-sheet { display: flex; flex-direction: column; gap: 14px; }
  .vis-title { font-size: 1.294rem; font-weight: 800; margin: 6px 0 0; color: var(--foam); }
  .vis-opts { display: flex; flex-direction: column; gap: 8px; }
  .vis-opt { display: flex; flex-direction: column; gap: 2px; text-align: left; min-height: 64px; padding: 12px 14px; background: var(--surface); border: 1px solid var(--border); border-radius: 16px; color: var(--foam); cursor: pointer; }
  .vis-opt small { color: var(--text-muted); font-size: 0.882rem; }
  .vis-opt.on { border-color: rgb(var(--color-ocean-text)); background: rgba(14, 165, 233, .1); }
  .form-status { display: flex; align-items: center; flex-wrap: wrap; gap: .5rem; padding: 10px 16px; font-size: 0.882rem; font-weight: 600; color: rgb(var(--color-danger-text)); }
  .form-status.off { color: var(--foam); }
  .status-retry { margin-left: auto; min-height: 48px; padding: 0 14px; background: none; border: 1px solid currentColor; border-radius: 10px; color: inherit; font-weight: 700; cursor: pointer; }
  .form-actions-inner {
    display: flex;
    gap: .75rem;
    justify-content: flex-end;
    margin: 0 auto;
    max-width: 1100px;
    padding: .75rem 1rem;
  }

  @media (max-width: 767.98px) {
    /* su telefono i due pulsanti riempiono la barra, a metà ciascuno */
    .form-actions-inner > .btn { flex: 1 1 0; min-width: 0; justify-content: center; }
    .form-actions-inner > .btn-primary { flex: 1.6 1 0; }}

  .group-checkboxes {
    display: flex;
    flex-direction: column;
    gap: .4rem;
  }

  .group-check {
    align-items: center;
    color: var(--foam);
    display: flex;
    font-size: 0.9rem;
    gap: .5rem;
    letter-spacing: 0;
    text-transform: none;
  }

  .group-check input {
    width: auto;
  }

  .derived { opacity: .75; cursor: default; }
  .autofill-hint {
    color: var(--text-muted, #6b8fa8);
    font-size: 0.9rem;
    margin-left: .75rem;
  }

  .autofill-result {
    border-radius: 6px;
    font-size: 0.9rem;
    margin-bottom: 1rem;
    padding: .5rem .75rem;
  }

  .autofill-result.success {
    background: #0d2f1a;
    border: 1px solid #1a5c30;
    color: #5cd98a;
  }

  .autofill-result.warn {
    background: #2a1f0a;
    border: 1px solid #5c3a00;
    color: #f0a040;
  }

  .autofill-result.error {
    background: #2a0d0d;
    border: 1px solid #5c1a1a;
    color: #f05050;
  }

  /* ── Nuova uscita essenziale (mockup 12) ── */
  .essential { display: flex; flex-direction: column; gap: 22px; padding-bottom: calc(110px + env(safe-area-inset-bottom)); }
  .detect-card { align-items: center; background: rgb(var(--color-sea-deep)); border: 1px solid var(--border); border-radius: 24px 24px 24px 8px; color: var(--foam); cursor: pointer; display: flex; gap: 14px; min-height: 72px; padding: 14px 16px; text-align: left; width: 100%; box-sizing: border-box; }
  .detect-card:disabled { opacity: .6; }
  .detect-icon { width: 48px; height: 48px; border-radius: 14px; background: rgba(14, 165, 233, .16); color: rgb(var(--color-ocean-text)); display: flex; align-items: center; justify-content: center; flex: none; }
  .detect-text { display: flex; flex: 1; flex-direction: column; gap: 2px; }
  .detect-text strong { font-size: 0.941rem; font-weight: 700; }
  .detect-text small { color: var(--text-muted); font-size: 0.882rem; }
  .ess-two { display: grid; gap: 10px; grid-template-columns: 1.3fr 1fr; }
  .ess-switch { align-items: center; color: var(--foam); display: flex; justify-content: space-between; gap: 12px; margin-top: 14px; min-height: 48px; font-size: 0.882rem; font-weight: 600; }
  .ess-end { margin-top: 10px; }
  .ess-chips { display: flex; flex-wrap: wrap; gap: 8px; }
  .form-actions-inner.ess-actions { flex-direction: column; align-items: stretch; gap: 6px; padding: 10px 16px; }
  .essential .field-missing { border-color: var(--border); }
  .ess-foot { color: var(--text-muted); font-size: 0.882rem; text-align: center; margin: 0; }
  .fl-inp[type="date"], .fl-inp[type="time"] { display: flex; align-items: center; text-align: left; -webkit-appearance: none; appearance: none; }

  /* ── Dati uscita (menu a righe, mockup 37) ── */
  .data-menu { display: flex; flex-direction: column; gap: 10px; padding-bottom: calc(100px + env(safe-area-inset-bottom)); }
  .menu-row { align-items: center; background: var(--surface); border: 1px solid var(--border); border-radius: 20px; color: var(--foam); cursor: pointer; display: flex; gap: 14px; min-height: 72px; padding: 14px 16px; text-align: left; width: 100%; box-sizing: border-box; }
  .menu-icon { width: 48px; height: 48px; border-radius: 14px; background: var(--surface-2); color: rgb(var(--color-ocean-text)); display: flex; align-items: center; justify-content: center; flex: none; }
  .menu-text { display: flex; flex: 1; min-width: 0; flex-direction: column; gap: 2px; }
  .menu-text strong { font-size: 0.941rem; font-weight: 700; }
  .menu-text small { color: var(--text-muted); font-size: 0.882rem; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
  .menu-status { color: rgb(var(--color-sand-text)); font-size: 0.882rem; font-weight: 700; flex: none; }
  .menu-status.done { color: rgb(var(--color-success-text)); }
  .menu-go { color: var(--text-muted); flex: none; }
  .section-bar { align-items: center; display: flex; flex-direction: column; gap: .25rem; margin-bottom: 1rem; }
  .section-bar h3 { color: var(--foam); font-size: 1.2rem; margin: 0; }
  .link-back { align-items: center; align-self: flex-start; background: none; border: none; color: var(--ocean); cursor: pointer; display: inline-flex; font-weight: 600; gap: .3rem; padding: .4rem 0; }
  .delete-link { display: flex; align-items: center; justify-content: center; gap: 8px; width: 100%; min-height: 52px; border-radius: 16px; background: transparent; border: 1px solid #7f1d1d; color: #fca5a5; cursor: pointer; font-size: 0.882rem; font-weight: 700; margin-top: 18px; }

  /* ── Modifica uscita: pagine interne (mockup 80–82) ── */
  .menu-shell { display: block; }
  .menu-page { display: flex; flex-direction: column; gap: 16px; padding-bottom: calc(150px + env(safe-area-inset-bottom)); }
  .mp-head { align-items: center; display: flex; gap: 12px; }
  .mp-titles { min-width: 0; }
  .mp-title { color: var(--foam); font-family: 'Fraunces', serif; font-size: 1.412rem; font-weight: 700; line-height: 1.15; margin: 0; }
  .mp-sub { color: var(--text-muted); font-size: 0.882rem; margin: 2px 0 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
  .mp-body { display: flex; flex-direction: column; gap: 18px; }
  .mf { display: flex; flex-direction: column; min-width: 0; }
  .mf.two { display: grid; gap: 10px 12px; grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .mf.two .span2 { grid-column: 1 / -1; margin: 0; }
  .fl-lab .opt { font-weight: 600; letter-spacing: .04em; text-transform: none; }
  .fl-lab.sub { letter-spacing: .1em; }
  .fl-error { align-items: flex-start; display: flex; gap: 5px; }
  .fl-error svg { flex: none; margin-top: 2px; }
  .fl-hint.center { text-align: center; }
  .when-grid { display: grid; gap: 10px 12px; grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .when-date { grid-column: 1 / -1; }
  .locked { position: relative; }
  .locked-inp { background: transparent; border-style: dashed; color: var(--text-muted); cursor: default; padding-right: 40px; }
  .locked-ic { color: var(--text-muted); position: absolute; right: 14px; top: 50%; transform: translateY(-50%); }
  .suffix { position: relative; }
  .suffix .fl-inp { padding-right: 56px; }
  .suffix span { color: var(--text-muted); font-size: 0.882rem; pointer-events: none; position: absolute; right: 14px; top: 50%; transform: translateY(-50%); }
  .card-head { align-items: flex-start; color: rgb(var(--color-ocean-text)); display: flex; gap: 10px; margin-bottom: 14px; }
  .card-head h3 { color: var(--foam); font-family: 'Fraunces', serif; font-size: 1.118rem; margin: 0; }
  .card-head p { color: var(--text-muted); font-size: 0.882rem; margin: 2px 0 0; }
  .fl-card.group { display: flex; flex-direction: column; gap: 18px; scroll-margin-top: 16px; }
  .fl-card.group .card-head { margin-bottom: 0; }
  .rating-card { align-items: stretch; display: flex; flex-direction: column; gap: 14px; }
  .rating-card .card-head { margin-bottom: 0; }
  .kind-note { align-items: center; background: rgba(14, 165, 233, .1); border-radius: 12px; color: var(--foam); display: flex; font-size: 0.882rem; gap: 8px; margin: 0; padding: 10px 12px; }
  .notes-area { min-height: 200px; }
  .segment { background: var(--surface); border: 1px solid var(--border); border-radius: 16px; display: grid; gap: 4px; grid-template-columns: 1fr 1fr; padding: 4px; }
  .segment button { background: none; border: 0; border-radius: 12px; color: var(--foam); cursor: pointer; font-size: 0.882rem; font-weight: 700; min-height: 48px; transition: background var(--motion-base, 200ms) var(--ease-standard, ease), color var(--motion-fast, 120ms) var(--ease-standard, ease); }
  .segment button.on { background: var(--ocean); color: rgb(var(--color-on-primary)); }
  .segment button:focus-visible, .wind-more:focus-visible, .delete-link:focus-visible, .detect-card:focus-visible { outline: 2px solid rgb(var(--color-ocean-text)); outline-offset: 2px; }
  .wind-more { align-items: center; align-self: flex-start; background: none; border: 1px solid var(--border-light); border-radius: 12px; color: var(--foam); cursor: pointer; display: inline-flex; font-weight: 700; gap: 6px; margin-top: 10px; min-height: 48px; padding: 0 14px; }
  .menu-row.active { background: rgba(14, 165, 233, .1); border-color: rgb(var(--color-ocean-text)); }
  .menu-status { align-items: center; display: inline-flex; gap: 3px; }
  .mp-actions { background: var(--surface); border-top: 1px solid var(--border); bottom: 0; display: flex; flex-direction: column; gap: 8px; left: 0; padding: 10px 16px calc(10px + env(safe-area-inset-bottom)); position: fixed; right: 0; z-index: 160; }
  .mp-actions .form-status { padding: 4px 0; }

  @media (min-width: 768px) {
    .session-form.is-menu { max-width: 1004px; padding-bottom: 2rem; }
    .menu-shell { align-items: start; display: grid; gap: 24px; grid-template-columns: 340px minmax(0, 640px); }
    .menu-shell .data-menu { padding-bottom: 0; position: sticky; top: 16px; }
    .menu-page { padding-bottom: 0; }
    .when-grid { grid-template-columns: repeat(3, minmax(0, 1fr)); }
    .when-date { grid-column: auto; }
    .mp-actions { border: 1px solid var(--border); border-radius: 16px; bottom: 12px; left: auto; position: sticky; right: auto; }}
</style>

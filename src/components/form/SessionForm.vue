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

    <!-- ═══ MODIFICA USCITA (menuMode): elenco di voci → una pagina per sezione. Da md: elenco a sinistra, pagina a destra ═══ -->
    <div v-else-if="menuMode" class="menu-shell" :class="{ 'has-page': activeSection }">

      <div v-if="!activeSection || isDesktop" class="data-menu">
        <button type="button" class="detect-card" :disabled="!canAutoFill || autoFilling || gpsLoading" @click="autoFillWeatherAndSea">
          <span class="detect-icon"><span v-if="autoFilling || gpsLoading" class="m-spinner" style="width:18px;height:18px"></span><RefreshCw v-else-if="hasAutoData" :size="22" aria-hidden="true" /><MapPin v-else :size="22" aria-hidden="true" /></span>
          <span class="detect-text">
            <strong>{{ gpsLoading ? t('sessionForm.fields.gpsDetecting') : (autoFilling ? t('sessionForm.autoFill.loading') : (hasAutoData ? t('sessionForm.autoFill.recalc') : t('sessionForm.menu.autofill'))) }}</strong>
            <small>{{ t('sessionForm.menu.autofillSub') }}</small>
          </span>
          <ChevronRight :size="20" class="menu-go" aria-hidden="true" />
        </button>
        <p v-if="autoFillMsg && !activeSection" class="autofill-result" :class="autoFillMsg.type" role="status">{{ autoFillMsg.text }}</p>
        <section v-for="g in menuGroups" :key="g.id" class="menu-group" :aria-labelledby="`mg-${g.id}`">
          <h3 :id="`mg-${g.id}`" class="menu-group-title">{{ g.title }}</h3>
          <button v-for="row in g.rows" :key="row.id" type="button" class="menu-row" :class="{ active: isDesktop && activeSection === row.id }" :aria-current="isDesktop && activeSection === row.id ? 'page' : undefined" @click="openRow(row.id)">
            <span class="menu-icon" :class="{ done: row.done }"><component :is="MENU_ICONS[row.id]" :size="22" aria-hidden="true" /></span>
            <span class="menu-text"><strong>{{ row.title }}</strong><small>{{ row.sub }}</small></span>
            <span class="menu-status fl-mono" :class="{ done: row.done }"><Check v-if="row.done" :size="14" aria-hidden="true" /> {{ row.status }}</span>
            <ChevronRight :size="18" class="menu-go" aria-hidden="true" />
          </button>
        </section>
        <button type="button" class="delete-link" @click="$emit('delete')"><Trash2 :size="18" aria-hidden="true" /> {{ t('sessionForm.menu.delete') }}</button>
      </div>

      <section v-if="activeSection" class="menu-page" :aria-labelledby="'mp-title'">
        <header class="mp-head">
          <button v-if="!isDesktop" type="button" class="fl-iconbtn" :aria-label="t('sessionMenu.backToMenu')" @click="leaveSection()"><ArrowLeft :size="22" aria-hidden="true" /></button>
          <div class="mp-titles">
            <h2 id="mp-title" class="mp-title">{{ sectionLabel(activeSection) }}</h2>
            <p v-if="headSub" class="mp-sub">{{ headSub }}</p>
          </div>
        </header>

        <div class="mp-body">

        <!-- GENERALE -->
        <template v-if="activeSection === 'general'">
          <div class="mf">
            <label class="fl-lab" for="mp-title-inp">{{ t('sessionMenu.titleLabel') }} <span class="opt">· {{ t('sessionMenu.optional') }}</span></label>
            <input id="mp-title-inp" v-model="f.title" type="text" class="fl-inp" aria-describedby="mp-title-help" :placeholder="f.location?.name?.trim() || t('sessionForm.fields.titlePlaceholder')" />
            <p id="mp-title-help" class="fl-hint">{{ t('sessionForm.fields.titleInfo') }}</p>
          </div>
          <div class="mf">
            <span class="fl-lab">{{ t('sessionMenu.when') }}</span>
            <div class="when-grid">
              <div class="when-date">
                <label class="fl-lab sub" for="mp-date">{{ t('sessionMenu.dateLabel') }} <span class="req" aria-hidden="true">*</span></label>
                <input id="mp-date" v-model="f.date" type="date" v-ph="'gg/mm/aaaa'" required class="fl-inp fl-mono" :class="{ 'fl-err': errDate }" :aria-invalid="errDate || undefined" aria-describedby="mp-date-err" />
                <p v-if="errDate" id="mp-date-err" class="fl-error" role="alert"><AlertTriangle :size="14" aria-hidden="true" /> {{ t('sessionForm.essential.dateRequired') }}</p>
              </div>
              <div>
                <label class="fl-lab sub" for="mp-start">{{ t('sessionMenu.startLabel') }}</label>
                <input id="mp-start" v-model="f.startTime" type="time" v-ph="'--:--'" class="fl-inp fl-mono" />
              </div>
              <div>
                <label class="fl-lab sub" for="mp-end">{{ t('sessionMenu.endLabel') }} <span class="opt">· {{ t('sessionMenu.optional') }}</span></label>
                <input id="mp-end" v-model="f.endTime" type="time" v-ph="'--:--'" class="fl-inp fl-mono" :class="{ 'fl-err': endBeforeStart }" :aria-invalid="endBeforeStart || undefined" aria-describedby="mp-end-err" />
                <p v-if="endBeforeStart" id="mp-end-err" class="fl-error" role="alert"><AlertTriangle :size="14" aria-hidden="true" /> {{ t('sessionMenu.endBeforeStart') }}</p>
              </div>
              <div class="when-date">
                <label class="fl-lab sub" for="mp-end-date">{{ t('sessionMenu.endDateLabel') }} <span class="opt">· {{ t('sessionMenu.optional') }}</span></label>
                <input id="mp-end-date" v-model="f.endDate" type="date" :min="f.date || undefined" v-ph="'gg/mm/aaaa'" class="fl-inp fl-mono" />
                <p v-if="durationHint" class="fl-hint fl-mono">{{ durationHint }}</p>
              </div>
            </div>
          </div>
          <div class="mf">
            <span id="mp-tech" class="fl-lab">{{ t('sessionMenu.techniqueLabel') }} <span class="opt">· {{ t('sessionMenu.optional') }}</span></span>
            <ChipGroup v-model="f.technique" :options="TECHNIQUES" labelledby="mp-tech" :cols="3" />
          </div>
          <div class="mf">
            <span id="mp-wtype" class="fl-lab">{{ t('sessionMenu.waterTypeLabel') }} <span class="opt">· {{ t('sessionMenu.optional') }}</span></span>
            <ChipGroup v-model="f.waterType" :options="WATER_CHIPS" labelledby="mp-wtype" />
            <p class="fl-hint">{{ t('sessionMenu.waterTypeNote') }}</p>
          </div>
        </template>

        <!-- LUOGO -->
        <template v-else-if="activeSection === 'location'">
          <button type="button" class="detect-card" :disabled="!canAutoFill || autoFilling || gpsLoading" @click="autoFillWeatherAndSea">
            <span class="detect-icon"><span v-if="autoFilling || gpsLoading" class="m-spinner" style="width:18px;height:18px"></span><RefreshCw v-else-if="hasAutoData" :size="22" aria-hidden="true" /><MapPin v-else :size="22" aria-hidden="true" /></span>
            <span class="detect-text">
              <strong>{{ gpsLoading ? t('sessionForm.fields.gpsDetecting') : (autoFilling ? t('sessionForm.autoFill.loading') : (hasAutoData ? t('sessionForm.autoFill.recalc') : t('sessionForm.menu.autofill'))) }}</strong>
              <small>{{ t('sessionForm.menu.autofillSub') }}</small>
            </span>
            <ChevronRight :size="20" class="menu-go" aria-hidden="true" />
          </button>
          <p v-if="!canAutoFill" class="fl-hint">{{ t('sessionForm.autoFill.warning') }}</p>
          <p v-if="autoFillMsg" class="autofill-result" :class="autoFillMsg.type" :role="autoFillMsg.type === 'error' ? 'alert' : 'status'">{{ autoFillMsg.text }}</p>
          <p v-if="autoFilling || autoFillMsg || hasAutoData" class="fl-hint">{{ t('sessionForm.autoFill.disclaimer') }}</p>
          <p v-if="geocodeMsg" class="fl-hint" role="status">{{ geocodeMsg }}</p>

          <div class="mf">
            <label class="fl-lab" for="loc-name">{{ t('sessionMenu.placeLabel') }} <span class="req" aria-hidden="true">*</span></label>
            <PlaceInput id="loc-name" v-model="f.location.name" v-model:lat="f.location.coords.lat" v-model:lng="f.location.coords.lng" :invalid="errPlace" required :placeholder="t('sessionForm.fields.locationNamePlaceholder')" @place="applyPlace" />
            <p v-if="errPlace" class="fl-error" role="alert"><AlertTriangle :size="14" aria-hidden="true" /> {{ t('sessionMenu.placeRequired') }}</p>
          </div>
          <div class="mf">
            <label class="fl-lab" for="mp-spot">{{ t('sessionMenu.spotLabel') }} <span class="opt">· {{ t('sessionMenu.optional') }}</span></label>
            <input id="mp-spot" v-model="f.location.spot" type="text" class="fl-inp" aria-describedby="mp-spot-help" :placeholder="t('sessionForm.fields.spotPlaceholder')" />
            <p id="mp-spot-help" class="fl-hint">{{ t('sessionForm.fields.spotInfo') }}</p>
          </div>
          <div class="mf">
            <LocationPicker :lat="f.location.coords.lat" :lng="f.location.coords.lng"
              @update:lat="v => f.location.coords.lat = v" @update:lng="v => f.location.coords.lng = v" @place="p => applyPlace(p, true)" />
          </div>
          <div class="mf two">
            <div>
              <label class="fl-lab" for="mp-lat">{{ t('sessionMenu.latLabel') }}</label>
              <div class="locked"><input id="mp-lat" :value="f.location.coords.lat ?? ''" type="text" readonly aria-readonly="true" class="fl-inp fl-mono locked-inp" placeholder="–" aria-describedby="mp-lock-help" /><Lock :size="16" class="locked-ic" role="img" :aria-label="t('sessionMenu.locked')" /></div>
            </div>
            <div>
              <label class="fl-lab" for="mp-lng">{{ t('sessionMenu.lngLabel') }}</label>
              <div class="locked"><input id="mp-lng" :value="f.location.coords.lng ?? ''" type="text" readonly aria-readonly="true" class="fl-inp fl-mono locked-inp" placeholder="–" aria-describedby="mp-lock-help" /><Lock :size="16" class="locked-ic" role="img" :aria-label="t('sessionMenu.locked')" /></div>
            </div>
          </div>
          <div class="mf">
            <label class="fl-lab" for="mp-region">{{ t('sessionMenu.regionLabel') }}</label>
            <div class="locked"><input id="mp-region" :value="f.location.region" type="text" readonly aria-readonly="true" class="fl-inp locked-inp" placeholder="–" aria-describedby="mp-lock-help" /><Lock :size="16" class="locked-ic" role="img" :aria-label="t('sessionMenu.locked')" /></div>
            <p id="mp-lock-help" class="fl-hint">{{ t('sessionMenu.lockedHint') }}</p>
          </div>
          <div class="mf">
            <label class="fl-lab" for="mp-locnotes">{{ t('sessionMenu.locationNotesLabel') }} <span class="opt">· {{ t('sessionMenu.optional') }}</span></label>
            <textarea id="mp-locnotes" v-model="f.location.notes" class="fl-inp" rows="3" aria-describedby="mp-locnotes-help" :placeholder="t('sessionForm.fields.locationNotesPlaceholder')"></textarea>
            <p id="mp-locnotes-help" class="fl-hint">{{ t('sessionForm.fields.locationNotesInfo') }}</p>
          </div>
        </template>

        <!-- VOTO -->
        <template v-else-if="activeSection === 'rating'">
          <div class="fl-card rating-card">
            <div class="card-head"><Star :size="20" aria-hidden="true" /><div><h3>{{ t('sessionMenu.ratingPrompt') }}</h3><p>{{ t('sessionMenu.ratingPromptSub') }}</p></div></div>
            <StarRating v-model="f.rating" :words="ratingWords" :label="t('sessionForm.fields.ratingLabel')" />
            <button v-if="f.rating > 0" type="button" class="fl-btn2" @click="f.rating = 0">{{ t('sessionMenu.ratingClear') }}</button>
          </div>
          <p class="fl-hint center">{{ t('sessionMenu.ratingTip') }}</p>
        </template>

        <!-- ACQUA E METEO -->
        <template v-else-if="activeSection === 'waterweather'">
          <div class="segment" role="group" :aria-label="t('sessionMenu.segment')">
            <button type="button" :aria-pressed="wwTab === 'water'" :class="{ on: wwTab === 'water' }" @click="jumpTo('water')">{{ t('sessionMenu.water') }}</button>
            <button type="button" :aria-pressed="wwTab === 'weather'" :class="{ on: wwTab === 'weather' }" @click="jumpTo('weather')">{{ t('sessionMenu.weather') }}</button>
          </div>

          <div id="mp-g-water" ref="waterGroup" class="fl-card group">
            <p class="kind-note"><Waves :size="16" aria-hidden="true" /> {{ t('sessionMenu.waterKindNote', { kind: t('sessionMenu.waterKind.' + (f.waterType || 'mare')) }) }}</p>
            <div class="card-head"><Waves :size="20" aria-hidden="true" /><div><h3>{{ waterSectionTitle }}</h3><p>{{ t('sessionMenu.waterSub') }}</p></div></div>

            <template v-if="isSea">
              <div class="mf">
                <span id="mp-sea" class="fl-lab">{{ t('sessionMenu.seaStateLabel') }} <span class="opt">· {{ t('sessionMenu.optional') }}</span></span>
                <ChipGroup v-model="f.sea.seaState" :options="SEA_CHIPS" labelledby="mp-sea" />
                <p class="fl-hint">{{ t('sessionForm.fields.seaStateInfo') }}</p>
              </div>
              <div class="mf two">
                <div>
                  <label class="fl-lab" for="mp-wh">{{ t('sessionMenu.waveHeight') }}</label>
                  <input id="mp-wh" v-model="f.sea.waveHeight" type="text" inputmode="decimal" class="fl-inp fl-mono" :placeholder="t('sessionForm.fields.waveHeightPlaceholder')" aria-describedby="mp-wh-help" />
                </div>
                <div>
                  <label class="fl-lab" for="mp-wp">{{ t('sessionMenu.wavePeriod') }}</label>
                  <input id="mp-wp" v-model="f.sea.wavePeriod" type="text" inputmode="decimal" class="fl-inp fl-mono" :placeholder="t('sessionForm.fields.wavePeriodPlaceholder')" aria-describedby="mp-wh-help" />
                </div>
                <p id="mp-wh-help" class="fl-hint span2">{{ t('sessionForm.fields.waveHeightInfo') }} {{ t('sessionForm.fields.wavePeriodInfo') }}</p>
              </div>
              <div class="mf">
                <span id="mp-tide" class="fl-lab">{{ t('sessionMenu.tideLabel') }} <span class="opt">· {{ t('sessionMenu.optional') }}</span></span>
                <ChipGroup v-model="f.sea.tide.state" :options="TIDE_CHIPS" labelledby="mp-tide" />
                <p class="fl-hint">{{ t('sessionForm.fields.tideInfo') }}</p>
              </div>
              <div class="mf">
                <label class="fl-lab" for="mp-tidenotes">{{ t('sessionMenu.tideNotesLabel') }} <span class="opt">· {{ t('sessionMenu.optional') }}</span></label>
                <input id="mp-tidenotes" v-model="f.sea.tide.notes" type="text" class="fl-inp" :placeholder="t('sessionForm.fields.tideNotesPlaceholder')" />
              </div>
            </template>

            <template v-else-if="isRiver">
              <div class="mf">
                <span id="mp-level" class="fl-lab">{{ t('sessionMenu.levelLabel') }} <span class="opt">· {{ t('sessionMenu.optional') }}</span></span>
                <ChipGroup v-model="f.sea.waterLevel" :options="LEVEL_CHIPS" labelledby="mp-level" :cols="3" />
                <p class="fl-hint">{{ t('sessionForm.fields.waterLevelInfo') }}</p>
              </div>
              <div class="mf">
                <span id="mp-rcur" class="fl-lab">{{ t('sessionMenu.currentLabel') }} <span class="opt">· {{ t('sessionMenu.optional') }}</span></span>
                <ChipGroup v-model="f.sea.current" :options="RIVER_CHIPS" labelledby="mp-rcur" />
                <p class="fl-hint">{{ t('sessionForm.fields.currentInfo') }}</p>
              </div>
            </template>

            <div v-else class="mf">
              <label class="fl-lab" for="mp-cur">{{ t('sessionMenu.currentLabel') }} <span class="opt">· {{ t('sessionMenu.optional') }}</span></label>
              <input id="mp-cur" v-model="f.sea.current" type="text" class="fl-inp" aria-describedby="mp-cur-help" :placeholder="t('sessionForm.fields.currentPlaceholder')" />
              <p id="mp-cur-help" class="fl-hint">{{ t('sessionForm.fields.currentInfo') }}</p>
            </div>
            <div v-if="isSea" class="mf">
              <label class="fl-lab" for="mp-cur">{{ t('sessionMenu.currentLabel') }} <span class="opt">· {{ t('sessionMenu.optional') }}</span></label>
              <input id="mp-cur" v-model="f.sea.current" type="text" class="fl-inp" aria-describedby="mp-cur-help" :placeholder="t('sessionForm.fields.currentPlaceholder')" />
              <p id="mp-cur-help" class="fl-hint">{{ t('sessionForm.fields.currentInfo') }}</p>
            </div>

            <div class="mf two">
              <div>
                <label class="fl-lab" for="mp-col">{{ t('sessionMenu.colorLabel') }}</label>
                <input id="mp-col" v-model="f.sea.waterColor" type="text" class="fl-inp" :placeholder="t('sessionForm.fields.waterColorPlaceholder')" aria-describedby="mp-col-help" />
              </div>
              <div>
                <label class="fl-lab" for="mp-wt">{{ t('sessionMenu.tempWater') }}</label>
                <div class="suffix"><input id="mp-wt" v-model.number="f.sea.waterTemp" type="number" step="0.5" inputmode="decimal" class="fl-inp fl-mono" aria-describedby="mp-col-help" /><span aria-hidden="true">°C</span></div>
              </div>
              <p id="mp-col-help" class="fl-hint span2">{{ t('sessionForm.fields.waterColorInfo') }}</p>
            </div>
          </div>

          <div id="mp-g-weather" ref="weatherGroup" class="fl-card group">
            <div class="card-head"><CloudSun :size="20" aria-hidden="true" /><div><h3>{{ t('sessionForm.sections.weather') }}</h3><p>{{ t('sessionMenu.weatherSub') }}</p></div></div>
            <div class="mf">
              <span id="mp-sky" class="fl-lab">{{ t('sessionMenu.sky') }} <span class="opt">· {{ t('sessionMenu.optional') }}</span></span>
              <ChipGroup v-model="f.weather.condition" :options="SKY_CHIPS" labelledby="mp-sky" />
            </div>
            <div class="mf">
              <span id="mp-wind" class="fl-lab">{{ t('sessionMenu.windDir') }} <span class="opt">· {{ t('sessionMenu.optional') }}</span></span>
              <ChipGroup v-model="f.weather.windDirection" :options="WIND8" labelledby="mp-wind" :cols="4" />
              <button type="button" class="wind-more" @click="windSheet = true"><Compass :size="16" aria-hidden="true" /> {{ t('sessionMenu.windMore') }}<span v-if="windIsIntermediate"> · {{ f.weather.windDirection }}</span></button>
              <p class="fl-hint">{{ t('sessionMenu.windMoreHint') }}</p>
            </div>
            <div class="mf two">
              <div>
                <label class="fl-lab" for="mp-ws">{{ t('sessionMenu.windSpeed') }}</label>
                <div class="suffix"><input id="mp-ws" v-model.number="f.weather.windSpeed" type="number" min="0" inputmode="decimal" class="fl-inp fl-mono" /><span aria-hidden="true">km/h</span></div>
              </div>
              <div>
                <label class="fl-lab" for="mp-ta">{{ t('sessionMenu.tempAir') }}</label>
                <div class="suffix"><input id="mp-ta" v-model.number="f.weather.tempAir" type="number" step="0.5" inputmode="decimal" class="fl-inp fl-mono" /><span aria-hidden="true">°C</span></div>
              </div>
            </div>
            <div class="mf">
              <label class="fl-lab" for="mp-pr">{{ t('sessionMenu.pressure') }} <span class="opt">· {{ t('sessionMenu.optional') }}</span></label>
              <div class="suffix"><input id="mp-pr" v-model.number="f.weather.pressure" type="number" inputmode="numeric" class="fl-inp fl-mono" aria-describedby="mp-pr-help" /><span aria-hidden="true">hPa</span></div>
              <p id="mp-pr-help" class="fl-hint">{{ t('sessionForm.fields.pressureInfo') }}</p>
            </div>
            <div class="mf">
              <label class="fl-lab" for="mp-wn">{{ t('sessionMenu.weatherNotes') }} <span class="opt">· {{ t('sessionMenu.optional') }}</span></label>
              <input id="mp-wn" v-model="f.weather.notes" type="text" class="fl-inp" :placeholder="t('sessionForm.fields.weatherNotesPlaceholder')" />
            </div>
          </div>
        </template>

        <!-- NOTE -->
        <template v-else-if="activeSection === 'notes'">
          <div class="fl-card">
            <div class="card-head"><StickyNote :size="20" aria-hidden="true" /><div><h3>{{ t('sessionMenu.notes') }}</h3><p>{{ t('sessionMenu.notesPromptSub') }}</p></div></div>
            <div class="mf">
              <label class="fl-lab" for="mp-notes">{{ t('sessionMenu.notesLabel') }} <span class="opt">· {{ t('sessionMenu.optional') }}</span></label>
              <textarea id="mp-notes" v-model="f.notes" class="fl-inp notes-area" rows="8" aria-describedby="mp-notes-help" :placeholder="t('sessionForm.fields.generalNotesPlaceholder')"></textarea>
              <p id="mp-notes-help" class="fl-hint">{{ t('sessionMenu.notesHelp') }}</p>
            </div>
          </div>
        </template>

        </div>

        <!-- Un solo «Salva» fisso in fondo -->
        <div class="mp-actions">
          <div v-if="!online || error" class="form-status" role="alert" :class="{ off: !online }">
            <template v-if="!online"><WifiOff :size="16" aria-hidden="true" /> {{ t('sessionMenu.offline') }}</template>
            <template v-else><AlertTriangle :size="16" aria-hidden="true" /> {{ t('sessionMenu.saveError') }}
              <button type="button" class="status-retry" :disabled="saving" @click="handleSubmit">{{ t('sessionMenu.retry') }}</button></template>
          </div>
          <button type="submit" class="fl-btn1" :disabled="saving || !online">
            <span v-if="saving" class="m-spinner" style="width:15px;height:15px"></span>
            {{ saving ? t('sessionForm.saving') : t('sessionForm.menu.save') }}
          </button>
        </div>
      </section>
    </div>

    <!-- Foglio: le 16 direzioni del vento -->
    <BottomSheet v-model="windSheet" :label="t('sessionMenu.windSheetTitle')">
      <div class="vis-sheet">
        <h2 class="vis-title">{{ t('sessionMenu.windSheetTitle') }}</h2>
        <ChipGroup :model-value="f.weather.windDirection" :options="WIND16" :label="t('sessionMenu.windSheetTitle')" :cols="2" @update:model-value="pickWind" />
        <button type="button" class="fl-btn1" @click="windSheet = false">{{ t('sessionMenu.done') }}</button>
      </div>
    </BottomSheet>


    <!-- Foglio dal basso: visibilità -->
    <BottomSheet v-model="visSheet" :label="t('sessionMenu.sheetTitle')">
      <div class="vis-sheet">
        <h2 class="vis-title">{{ t('sessionMenu.sheetTitle') }}</h2>
        <div class="vis-opts" role="radiogroup" :aria-label="t('sessionMenu.visibility')">
          <button v-for="v in ['private', 'users', 'group']" :key="v" type="button" class="vis-opt" :class="{ on: f.visibility === v }" role="radio" :aria-checked="f.visibility === v" @click="f.visibility = v">
            <strong>{{ t(`sessionForm.visibility.${v}`) }}</strong>
            <small>{{ t(`session.ongoing.${({ private: 'visPrivateHint', users: 'visUsersHint', group: 'visGroupHint' })[v]}`) }}</small>
          </button>
        </div>
        <div v-if="f.visibility === 'group'" class="group-checkboxes">
          <label v-for="g in groups" :key="g._id" class="group-check"><input type="checkbox" :value="g._id" v-model="f.allowedGroups" /> {{ g.name }}</label>
          <span v-if="!groups.length" class="text-muted" style="font-size:0.9rem">{{ t('sessionForm.fields.noGroups') }}</span>
        </div>
        <button type="button" class="fl-btn1" @click="visSheet = false">{{ t('sessionMenu.done') }}</button>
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
    <div v-else-if="menuMode ? (menuHome && (!online || error)) : true" class="form-actions">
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
  import { Search, Globe, Clock, Fish, ChevronRight, ArrowLeft, MapPin, RefreshCw, Trash2, FileText, Waves, Star, Eye, StickyNote, WifiOff, AlertTriangle, Check, Lock, Compass, CloudSun, Sun, Cloud, CloudRain, Wind, CloudFog, Droplet, Droplets } from 'lucide-vue-next'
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
  watch([menuMode, isDesktop], ([m, d]) => { if (m && d && !activeSection.value) activeSection.value = 'general' }, { immediate: true })

  function openSection(id) {
    activeSection.value = id
    showErr.value = false
    nextTick(() => window.scrollTo({ top: 0 }))
  }
  // Visibilità = foglio dal basso (dialogo centrato su desktop), tutte le altre voci = pagina a sé
  function openRow(id) {
    if (id === 'visibility') { visSheet.value = true; return }
    if (isDesktop.value && activeSection.value && activeSection.value !== id) { leaveSection(id); return }
    if (activeSection.value !== id) openSection(id)
  }
  function sectionLabel(id) {
    return { general: t('sessionMenu.general'), rating: t('sessionMenu.rating'), waterweather: t('sessionMenu.waterWeather'), notes: t('sessionMenu.notes') }[id] || t(`sessionForm.sections.${id}`)
  }
  const menuGroups = computed(() => {
    const done = t('sessionForm.menu.filled'), todo = t('sessionForm.menu.toAdd')
    const hasObj = o => Object.values(o || {}).some(v => v && typeof v === 'object' ? hasObj(v) : (v !== '' && v !== null && v !== undefined && v !== 0))
    const row = (id, title, sub, ok, status) => ({ id, title, sub, done: ok, status: status || (ok ? done : todo) })
    return [
      { id: 'main', title: t('sessionMenu.main'), rows: [
        row('general', t('sessionMenu.general'), t('sessionMenu.generalSub'), !!f.value.date),
        row('location', t('sessionForm.sections.location'), t('sessionForm.menu.sub.location'), !!f.value.location.name),
        row('rating', t('sessionMenu.rating'), t('sessionMenu.ratingSub'), f.value.rating > 0, f.value.rating > 0 ? `${f.value.rating}/5` : t('sessionMenu.ratingNone'))
      ] },
      { id: 'other', title: t('sessionMenu.other'), rows: [
        row('waterweather', t('sessionMenu.waterWeather'), t('sessionMenu.waterWeatherSub'), hasObj(f.value.sea) || hasObj(f.value.weather)),
        row('visibility', t('sessionMenu.visibility'), t('sessionMenu.sheetTitle'), true, t(`sessionForm.visibility.${f.value.visibility || 'private'}`)),
        row('notes', t('sessionMenu.notes'), t('sessionMenu.notesSub'), !!f.value.notes, f.value.notes ? done : t('sessionMenu.notesEmpty'))
      ] }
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
      const ok = await confirmDialog(t('unsaved.message'), { title: t('unsaved.title'), confirmLabel: t('unsaved.leave'), cancelLabel: t('unsaved.stay') })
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
    activeSection.value = null
  }

  // Salvataggio di una sezione riuscito: si torna al menu
  watch(() => props.saving, (now, was) => {
    if (!was || now || !sectionSavePending) return
    sectionSavePending = false
    if (props.error) return
    savedSnap = baseSnap.value
    if (activeSection.value && !isDesktop.value) activeSection.value = null
  })
  // Dentro una sezione, «indietro» (freccia o gesto) torna al menu dell'uscita invece di uscire dalla pagina
  onBeforeRouteLeave(() => {
    if (menuMode.value && activeSection.value && !isDesktop.value) { leaveSection(); return false }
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
      const bad = !f.value.date || endBeforeStart.value ? 'general' : (!f.value.location.name?.trim() ? 'location' : null)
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

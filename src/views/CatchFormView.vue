<template>
  <div class="fs-flow">
    <div v-if="!ready" class="state-center"><div class="m-spinner"></div></div>

    <template v-else>
      <!-- ───── Passi: B4 (quale), B5 (cerca), B6 (quanto è grande), B7 (foto e salva) ───── -->
      <div v-if="inSteps" class="fs-top">
        <button type="button" class="fs-back m-press" @click="back"><ChevronLeft :size="22" aria-hidden="true" /> {{ t('fishing.step.back') }}</button>
        <template v-if="isNew && stepN">
          <span class="fs-steps" aria-hidden="true"><i v-for="n in 3" :key="n" :class="{ on: n <= stepN }"></i></span>
          <b class="fs-stepn">{{ t('fishing.step.of', { n: stepN }) }}</b>
        </template>
      </div>
      <PageHeader v-else :title="headerTitle" :subtitle="headerSub" :back="depth() > 0 ? true : leaveTo" :fishy="false" tone="pesca" />

      <div v-if="error" class="fs-banner fs-banner-dg" role="alert">
        <AlertTriangle :size="22" aria-hidden="true" /><span>{{ t('fishing.done.saveError') }}</span>
        <button type="button" :disabled="saving" @click="save(false)">{{ t('fishing.done.retry') }}</button>
      </div>

      <!-- B4: che pesce hai preso? -->
      <main v-if="page === 'pesce'" class="fs-page">
        <h1 class="fs-title">{{ t('fishing.pick.title') }}</h1>
        <p class="fs-sub">{{ t('fishing.pick.sub') }}</p>
        <div class="fs-tiles">
          <button v-for="s in tiles" :key="s" type="button" class="fs-tile m-press" :aria-pressed="same(draft.species, s)" @click="choose(s)">
            <img v-if="fishArtUrl(s)" :src="fishArtUrl(s)" alt="" draggable="false" /><Fish v-else :size="54" aria-hidden="true" />
            <span v-if="same(draft.species, s)" class="fs-tick"><i><Check :size="20" :stroke-width="3.2" /></i> {{ s }}</span>
            <span v-else>{{ s }}</span>
          </button>
          <button type="button" class="fs-tile fs-tile-unk m-press" :aria-pressed="same(draft.species, t('fishing.pick.unknownName'))" @click="choose(t('fishing.pick.unknownName'))">
            <Fishy expression="perplesso" expr="perplesso" :size="76" />
            <span>{{ t('fishing.pick.unknown') }}<small>{{ t('fishing.pick.unknownSub') }}</small></span>
          </button>
        </div>
        <button type="button" class="sx-btn m-press" @click="go('cerca')"><Search :size="22" aria-hidden="true" /> {{ t('fishing.pick.search') }}</button>
      </main>

      <!-- B5: cerca un pesce -->
      <main v-else-if="page === 'cerca'" class="fs-page">
        <h1 class="fs-title">{{ t('fishing.search.title') }}</h1>
        <label class="fs-inp-ic">
          <Search :size="24" aria-hidden="true" />
          <input ref="searchEl" v-model="query" class="fs-inp" type="text" autocomplete="off" :placeholder="t('fishing.search.placeholder')" :aria-label="t('fishing.search.title')" />
        </label>
        <button v-if="query" type="button" class="fs-link" @click="query = ''"><X :size="20" aria-hidden="true" /> {{ t('fishing.search.clear') }}</button>
        <ul v-if="results.length" class="sx-list" role="list">
          <li v-for="r in results" :key="r.gbifKey || r._id || r.scientificName">
            <button type="button" class="sx-row m-press" @click="choose(nameOf(r), true)">
              <FishThumb :species="nameOf(r)" />
              <span class="sx-rt"><b>{{ nameOf(r) }}</b><span v-if="r.matchedAlias">{{ t('fishing.search.also', { name: r.matchedAlias }) }}</span><span v-else-if="r.scientificName">{{ r.scientificName }}</span></span>
              <ChevronRight :size="22" class="sx-chev" aria-hidden="true" />
            </button>
          </li>
        </ul>
        <p v-else-if="searching" class="sx-note" role="status">{{ t('fishing.search.loading') }}</p>
        <p v-else-if="query.trim().length >= 2" class="sx-note" role="status">{{ t('fishing.search.none') }}</p>
        <section class="sx-card">
          <h2 class="sx-t">{{ t('fishing.search.notFound') }}</h2>
          <p class="sx-p">{{ t('fishing.search.notFoundText') }}</p>
          <button type="button" class="sx-btn m-press" @click="writeName"><Pencil :size="22" aria-hidden="true" /> {{ t('fishing.search.write') }}</button>
          <button type="button" class="fs-link" @click="go('manca')">{{ t('fishing.search.missing') }}</button>
        </section>
      </main>

      <!-- B6: quanto è grande? -->
      <main v-else-if="page === 'misure'" class="fs-page">
        <h1 class="fs-title">{{ t('fishing.size.title') }}</h1>
        <div class="fs-pic">
          <img v-if="fishArtUrl(draft.species)" :src="fishArtUrl(draft.species)" alt="" draggable="false" /><Fish v-else :size="110" aria-hidden="true" />
          <span class="fs-ruler" aria-hidden="true"></span>
        </div>
        <section class="fs-meas">
          <b id="m-len">{{ t('fishing.size.length') }}</b>
          <div class="fs-mrow">
            <button type="button" class="fs-pm m-press" :aria-label="t('fishing.size.lengthLess')" @click="bump('lengthCm', -1, { start: 31, decimals: 0 })"><Minus :size="34" :stroke-width="3" aria-hidden="true" /></button>
            <span class="fs-val"><input v-model="lenText" type="text" inputmode="decimal" autocomplete="off" aria-labelledby="m-len" :placeholder="t('fishing.size.empty')" /><span>{{ t('fishing.size.cm') }}</span></span>
            <button type="button" class="fs-pm m-press" :aria-label="t('fishing.size.lengthMore')" @click="bump('lengthCm', 1, { start: 29, decimals: 0 })"><Plus :size="34" :stroke-width="3" aria-hidden="true" /></button>
          </div>
        </section>
        <section class="fs-meas">
          <b id="m-wei">{{ t('fishing.size.weight') }}</b>
          <div class="fs-mrow">
            <button type="button" class="fs-pm m-press" :aria-label="t('fishing.size.weightLess')" @click="bump('weightKg', -0.1, { start: 0.6, decimals: 1 })"><Minus :size="34" :stroke-width="3" aria-hidden="true" /></button>
            <span class="fs-val"><input v-model="weiText" type="text" inputmode="decimal" autocomplete="off" aria-labelledby="m-wei" :placeholder="t('fishing.size.empty')" /><span>{{ t('fishing.size.kg') }}</span></span>
            <button type="button" class="fs-pm m-press" :aria-label="t('fishing.size.weightMore')" @click="bump('weightKg', 0.1, { start: 0.4, decimals: 1 })"><Plus :size="34" :stroke-width="3" aria-hidden="true" /></button>
          </div>
          <p class="fs-hint">{{ t('fishing.size.unknown') }}</p>
        </section>
        <div class="fs-switch">
          <span id="m-rel">{{ t('fishing.size.released') }}</span>
          <span class="fs-seg2" role="group" aria-labelledby="m-rel">
            <button type="button" :aria-pressed="!!draft.released" @click="draft.released = true">{{ t('fishing.size.yes') }}</button>
            <button type="button" :aria-pressed="!draft.released" @click="draft.released = false">{{ t('fishing.size.no') }}</button>
          </span>
        </div>
      </main>

      <!-- B7: bravo, foto e salva (anche «il tuo pesce» quando lo si modifica) -->
      <main v-else-if="page === 'foto'" class="fs-page fs-tall">
        <div v-if="isNew" class="fs-bravo">
          <FishyAnimated state="ok" :size="190" />
          <h1 class="fs-title">{{ headline ? t('fishing.done.bravo', { art: headline }) : t('fishing.done.bravoUnknown') }}</h1>
          <p v-if="measures">{{ measures }}</p>
        </div>
        <template v-else>
          <div class="fs-bravo">
            <FishThumb :species="draft.species" :media="savedMedia" large />
            <h1 class="fs-title">{{ draft.species }}</h1>
            <p v-if="measures">{{ measures }}</p>
          </div>
          <div class="fs-two">
            <button type="button" class="sx-btn m-press" @click="go('pesce')"><Fish :size="22" aria-hidden="true" /> {{ t('fishing.done.changeFish') }}</button>
            <button type="button" class="sx-btn m-press" @click="go('misure')"><Ruler :size="22" aria-hidden="true" /> {{ t('fishing.done.changeSize') }}</button>
          </div>
        </template>

        <div v-if="!online" class="fs-banner" role="status"><WifiOff :size="22" aria-hidden="true" /><span>{{ t('fishing.done.offlineNote') }}</span></div>
        <div v-if="blocked" class="fs-banner fs-banner-dg" role="alert"><AlertTriangle :size="22" aria-hidden="true" /><span>{{ windowMessage }}</span><button type="button" @click="go('ora')">{{ t('fishing.timeFix.title') }}</button></div>

        <section class="sx-card">
          <div v-if="!savedMedia.length && !pendingPreviews.length" class="fs-here-top">
            <span class="sx-o sx-o-sun" aria-hidden="true"><Camera :size="26" /></span>
            <span class="sx-rt"><b>{{ t('fishing.done.photoTitle') }}</b><span>{{ t('fishing.done.photoSub') }}</span></span>
          </div>
          <template v-else>
            <h2 class="sx-t">{{ t('fishing.done.yourPhotos') }}</h2>
            <div class="fs-gal-hidden"><CatchGallery v-if="savedMedia.length" ref="gallery" :media="savedMedia" :can-delete="canDeleteMedia" :meta="viewerMeta" @remove="removeSaved" /></div>
            <div class="fs-photos">
              <div v-for="(m, i) in savedMedia" :key="m._id || m.url" class="fs-ph">
                <button type="button" class="fs-ph-open" :aria-label="t('catchGallery.open', { n: i + 1, total: savedMedia.length })" @click="gallery?.open(i, $event.currentTarget)"><CatchThumb :media="[m]" fluid /></button>
                <button v-if="canDeleteMedia" type="button" class="fs-ph-x" @click="removeSaved(m)"><X :size="18" :stroke-width="3" aria-hidden="true" /> {{ t('fishing.done.photoRemove') }}</button>
              </div>
              <div v-for="(p, i) in pendingPreviews" :key="p.key" class="fs-ph">
                <span class="fs-ph-open"><CatchThumb :media="[p]" fluid /></span>
                <span class="fs-ph-wait">{{ t('fishing.done.photoPending') }}</span>
                <button type="button" class="fs-ph-x" @click="removePending(i)"><X :size="18" :stroke-width="3" aria-hidden="true" /> {{ t('fishing.done.photoRemove') }}</button>
              </div>
            </div>
          </template>
        </section>
        <button type="button" class="fs-link" @click="go('altro')">{{ t('fishing.done.moreLink') }}</button>
        <button v-if="!isNew" type="button" class="fs-link fs-link-dg" :disabled="saving" @click="remove">{{ t('fishing.done.deleteFish') }}</button>
        <p class="fs-hint">{{ t('fishing.done.draftKept') }}</p>
      </main>

      <!-- B8: altri particolari -->
      <main v-else-if="page === 'altro'" class="fs-page">
        <section>
          <span id="o-bait" class="fs-lab">{{ t('fishing.more.bait') }}</span>
          <div class="fs-chips" role="group" aria-labelledby="o-bait">
            <button v-for="b in baitChips" :key="b" type="button" :aria-pressed="same(draft.baitUsed, b)" @click="draft.baitUsed = same(draft.baitUsed, b) ? '' : b">{{ b }}</button>
            <button type="button" :aria-pressed="baitOther" @click="baitOtherOpen = !baitOtherOpen">{{ t('fishing.more.baitOtherChip') }}</button>
          </div>
          <input v-if="baitOther" v-model="draft.baitUsed" class="fs-inp" style="margin-top:10px" type="text" :placeholder="t('fishing.more.baitPlaceholder')" :aria-label="t('fishing.more.baitOther')" list="catch-bait-suggestions" />
        </section>
        <section>
          <span id="o-btype" class="fs-lab">{{ t('fishing.more.baitType') }}</span>
          <div class="fs-chips" role="group" aria-labelledby="o-btype">
            <button v-for="o in BAIT_TYPES" :key="o.v" type="button" :aria-pressed="draft.baitType === o.v" @click="draft.baitType = draft.baitType === o.v ? '' : o.v">{{ t(`fishing.more.${o.k}`) }}</button>
          </div>
        </section>
        <label class="fs-field">
          <span class="fs-lab">{{ t('fishing.more.presentation') }}</span>
          <span class="fs-inp-ic"><Anchor :size="22" aria-hidden="true" /><input v-model="draft.baitPresentation" class="fs-inp" type="text" :placeholder="t('fishing.more.presentationPh')" /></span>
        </label>
        <label class="fs-field">
          <span class="fs-lab">{{ t('fishing.more.time') }}</span>
          <span class="fs-inp-ic"><Clock :size="22" aria-hidden="true" /><input id="catch-time" v-model="draft.time" class="fs-inp" type="time" :aria-invalid="blocked || undefined" /></span>
          <span class="fs-hint">{{ t('fishing.more.timeHint') }}</span>
        </label>
        <div v-if="blocked" class="fs-banner fs-banner-dg" role="alert"><AlertTriangle :size="22" aria-hidden="true" /><span>{{ windowMessage }}</span><button type="button" @click="go('ora')">{{ t('fishing.timeFix.title') }}</button></div>
        <div class="fs-two">
          <label class="fs-field"><span class="fs-lab">{{ t('fishing.more.far') }}</span><input v-model.number="draft.distance" class="fs-inp" type="number" inputmode="decimal" min="0" step="any" :placeholder="t('fishing.more.farPh')" /></label>
          <label class="fs-field"><span class="fs-lab">{{ t('fishing.more.dir') }}</span><input v-model="draft.direction" class="fs-inp" type="text" :placeholder="t('fishing.more.dirPh')" /></label>
        </div>
        <label class="fs-field">
          <span class="fs-lab">{{ t('fishing.more.fight') }}</span>
          <span class="fs-inp-ic"><Clock :size="22" aria-hidden="true" /><input v-model.number="draft.fightMinutes" class="fs-inp" type="number" inputmode="numeric" min="0" step="1" :placeholder="t('fishing.more.fightPh')" /></span>
        </label>
        <ul class="sx-list" role="list"><li>
          <button type="button" class="sx-row m-press" @click="go('amo')">
            <span class="sx-o sx-o-sun" aria-hidden="true"><Anchor :size="24" /></span>
            <span class="sx-rt"><b>{{ t('fishing.more.rig') }}</b><span>{{ t('fishing.more.rigSub') }}</span></span>
            <ChevronRight :size="22" class="sx-chev" aria-hidden="true" />
          </button>
        </li></ul>
        <label class="fs-field">
          <span class="fs-lab">{{ t('fishing.more.notes') }}</span>
          <textarea v-model="draft.notes" class="fs-inp" rows="3" :placeholder="t('fishing.more.notesPh')"></textarea>
        </label>
      </main>

      <!-- B11: amo, piombo e filo -->
      <main v-else-if="page === 'amo'" class="fs-page">
        <label class="fs-field">
          <span class="fs-lab">{{ t('fishing.rig.name') }}</span>
          <input v-model="draft.rigUsed" class="fs-inp" type="text" />
          <span class="fs-hint">{{ t('fishing.rig.nameHint') }}</span>
        </label>
        <section>
          <span id="r-type" class="fs-lab">{{ t('fishing.rig.type') }}</span>
          <div class="fs-chips" role="group" aria-labelledby="r-type">
            <button v-for="o in rigTypes" :key="o.v" type="button" :aria-pressed="same(draft.rigType, o.v)" @click="draft.rigType = same(draft.rigType, o.v) ? '' : o.v">{{ o.l }}</button>
          </div>
        </section>
        <div class="fs-two">
          <label class="fs-field"><span class="fs-lab">{{ t('fishing.rig.hookSize') }}</span><input v-model="draft.hookSize" class="fs-inp" type="text" /></label>
          <label class="fs-field"><span class="fs-lab">{{ t('fishing.rig.hookType') }}</span><input v-model="draft.hookType" class="fs-inp" type="text" /></label>
          <label class="fs-field"><span class="fs-lab">{{ t('fishing.rig.sinkerW') }}</span><input v-model.number="draft.sinkerWeight" class="fs-inp" type="number" inputmode="decimal" min="0" step="any" /></label>
          <label class="fs-field"><span class="fs-lab">{{ t('fishing.rig.sinkerType') }}</span><input v-model="draft.sinkerType" class="fs-inp" type="text" /></label>
          <label class="fs-field"><span class="fs-lab">{{ t('fishing.rig.line') }}</span><input v-model.number="draft.lineMainLb" class="fs-inp" type="number" inputmode="decimal" min="0" step="any" /></label>
          <label class="fs-field"><span class="fs-lab">{{ t('fishing.rig.leader') }}</span><input v-model.number="draft.leaderLb" class="fs-inp" type="number" inputmode="decimal" min="0" step="any" /></label>
        </div>
        <label class="fs-field"><span class="fs-lab">{{ t('fishing.rig.swivel') }}</span><input v-model="draft.swivel" class="fs-inp" type="text" :placeholder="t('fishing.rig.swivelPh')" /></label>
        <ul class="sx-list" role="list"><li>
          <button type="button" class="sx-row m-press" @click="glossOpen = true">
            <span class="sx-o sx-o-sea" aria-hidden="true"><HelpCircle :size="24" /></span>
            <span class="sx-rt"><b>{{ t('fishing.rig.help') }}</b><span>{{ t('fishing.rig.helpSub') }}</span></span>
            <ChevronRight :size="22" class="sx-chev" aria-hidden="true" />
          </button>
        </li></ul>
        <BottomSheet v-model="glossOpen" :label="t('fishing.rig.helpTitle')">
          <div class="fs-sheet">
            <h2>{{ t('fishing.rig.helpTitle') }}</h2>
            <p v-for="k in GLOSS" :key="k" class="sx-p">{{ t(`fishing.rig.glossary.${k}`) }}</p>
            <button type="button" class="sx-btn sx-btn-main m-press" @click="glossOpen = false">{{ t('fishing.rig.done') }}</button>
          </div>
        </BottomSheet>
      </main>

      <!-- B12: l'ora non torna -->
      <main v-else-if="page === 'ora'" class="fs-page">
        <div class="fs-fishycard">
          <Fishy expr="perplesso" :size="110" />
          <p v-if="fix" class="sx-p">{{ t('fishing.timeFix.written') }} <b>{{ fix.time }}</b>{{ t('fishing.timeFix.butDay') }} {{ fix.side === 'before' ? t('fishing.timeFix.started') : t('fishing.timeFix.ended') }} <b>{{ fix.side === 'before' ? session?.startTime : session?.endTime }}</b>.</p>
        </div>
        <div v-if="fix" class="fs-opts" role="radiogroup" :aria-label="t('fishing.timeFix.title')">
            <button type="button" class="sx-row fs-opt m-press" role="radio" :aria-checked="fixChoice === 'extend'" :class="{ on: fixChoice === 'extend' }" @click="fixChoice = 'extend'">
              <span class="sx-o sx-o-sun" aria-hidden="true"><Clock :size="24" /></span>
              <span class="sx-rt"><b>{{ t('fishing.timeFix.extend') }}</b><span>{{ fix.side === 'before' ? t('fishing.timeFix.extendStart', { time: fix.time }) : t('fishing.timeFix.extendEnd', { time: fix.time }) }}</span></span>
              <span class="fs-radio" aria-hidden="true"><Check v-if="fixChoice === 'extend'" :size="22" :stroke-width="3.2" /></span>
            </button>
            <button type="button" class="sx-row fs-opt m-press" role="radio" :aria-checked="fixChoice === 'wrong'" :class="{ on: fixChoice === 'wrong' }" @click="fixChoice = 'wrong'">
              <span class="sx-o sx-o-sea" aria-hidden="true"><Pencil :size="24" /></span>
              <span class="sx-rt"><b>{{ t('fishing.timeFix.wrong') }}</b><span>{{ t('fishing.timeFix.wrongSub') }}</span></span>
              <span class="fs-radio" aria-hidden="true"><Check v-if="fixChoice === 'wrong'" :size="22" :stroke-width="3.2" /></span>
            </button>
        </div>
      </main>

      <!-- B13: manca un pesce? -->
      <main v-else-if="page === 'manca'" class="fs-page">
        <label class="fs-field">
          <span class="fs-lab">{{ t('fishing.missing.name') }}</span>
          <span class="fs-inp-ic"><Fish :size="22" aria-hidden="true" /><input v-model="missingName" class="fs-inp" type="text" autocomplete="off" /></span>
        </label>
        <label class="fs-field">
          <span class="fs-lab">{{ t('fishing.missing.more') }}</span>
          <textarea v-model="missingNote" class="fs-inp" rows="3" :placeholder="t('fishing.missing.morePh')"></textarea>
        </label>
        <p class="fs-banner fs-banner-ok"><Check :size="22" aria-hidden="true" /><span>{{ t('fishing.missing.meanwhile') }}</span></p>
      </main>

      <!-- Barre in basso, sempre visibili -->
      <div v-if="barKind" class="fs-bar">
        <div class="fs-bar-in">
          <template v-if="barKind === 'next'">
            <button type="button" class="sx-btn sx-btn-main m-press" :disabled="!canNext" @click="next">{{ t('fishing.pick.next') }}</button>
          </template>
          <template v-else-if="barKind === 'save'">
            <template v-if="page === 'foto'">
              <label class="sx-btn sx-btn-main m-press fs-file"><Camera :size="26" aria-hidden="true" /> {{ t('fishing.done.take') }}
                <input type="file" accept="image/*,video/*" capture="environment" class="sr-only" @change="pickPhotos" /></label>
              <label class="sx-btn m-press fs-file"><ImageIcon :size="22" aria-hidden="true" /> {{ t('fishing.done.gallery') }}
                <input type="file" accept="image/*,video/*" multiple class="sr-only" @change="pickPhotos" /></label>
            </template>
            <div :class="isNew && page === 'foto' && session?.status === 'ongoing' ? 'fs-bar-two' : ''">
              <button type="button" class="sx-btn m-press" :class="{ 'sx-btn-main': page !== 'foto' }" :disabled="saving || !draft.species?.trim()" @click="save(false)">
                <span v-if="saving" class="m-spinner" style="width:20px;height:20px"></span><Check v-else :size="22" :stroke-width="3" aria-hidden="true" /> {{ t('fishing.done.save') }}
              </button>
              <button v-if="isNew && page === 'foto' && session?.status === 'ongoing'" type="button" class="sx-btn m-press" :disabled="saving || !draft.species?.trim()" @click="save(true)"><Plus :size="22" aria-hidden="true" /> {{ t('fishing.done.saveMore') }}</button>
            </div>
          </template>
          <template v-else-if="barKind === 'back'">
            <button type="button" class="sx-btn sx-btn-main m-press" @click="back"><Check :size="26" :stroke-width="3" aria-hidden="true" /> {{ t('fishing.more.save') }}</button>
          </template>
          <template v-else-if="barKind === 'fix'">
            <button type="button" class="sx-btn sx-btn-main m-press" @click="confirmFix"><Check :size="26" :stroke-width="3" aria-hidden="true" /> {{ t('fishing.timeFix.ok') }}</button>
          </template>
          <template v-else-if="barKind === 'send'">
            <button type="button" class="sx-btn sx-btn-main m-press" :disabled="missingName.trim().length < 2 || sending" @click="sendMissing"><Send :size="24" aria-hidden="true" /> {{ t('fishing.missing.send') }}</button>
          </template>
        </div>
      </div>

      <datalist id="catch-bait-suggestions"><option v-for="b in baitSuggestions" :key="b" :value="b" /></datalist>
    </template>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onBeforeUnmount, watch, nextTick } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { AlertTriangle, Camera, Image as ImageIcon, ChevronLeft, ChevronRight, Check, Plus, Minus, X, Search, Pencil, Fish, Ruler, Clock, Anchor, HelpCircle, Send, WifiOff } from 'lucide-vue-next'
import PageHeader from '../components/PageHeader.vue'
import Fishy from '../components/Fishy.vue'
import FishyAnimated from '../components/FishyAnimated.vue'
import FishThumb from '../components/fishing/FishThumb.vue'
import CatchGallery from '../components/CatchGallery.vue'
import CatchThumb from '../components/CatchThumb.vue'
import BottomSheet from '../components/motion/BottomSheet.vue'
import { useSessionStore } from '../stores/sessions.js'
import { useAuthStore } from '../stores/auth.js'
import api from '../utils/api.js'
import { visibleMedia, isAuthor } from '../utils/catchMedia.js'
import { useToast } from '../composables/useToast.js'
import { useBaitSuggestions } from '../composables/useBaitSuggestions.js'
import { useSpecies } from '../composables/useSpecies.js'
import { useOnline } from '../composables/useOnline.js'
import { confirmDialog } from '../composables/useConfirm.js'
import { setLastCatchChange } from '../composables/useUndoCatch.js'
import { checkCatchTime } from '../utils/catchWindow.js'
import { fishArtUrl, COMMON_FISH } from '../utils/fishArt.js'
import { STEPS, stepNumber, canAdvance, guardPage, measuresLine, stepValue, saveDraft, loadDraft, clearDraft, resumeStep, catchHeadline, timeFixOptions } from '../utils/catchFlow.js'
import '../assets/weather-simple.css'
import '../assets/fishing-simple.css'

const { t } = useI18n()
const route = useRoute()
const router = useRouter()
const store = useSessionStore()
const auth = useAuthStore()
const { toast } = useToast()
const { fetchBaitSuggestions } = useBaitSuggestions()
const { fetchSuggestions, searchSpecies, reportMissingSpecies } = useSpecies()
const online = useOnline()

const sessionId = route.params.id
const isNew = computed(() => route.params.index === 'new')
const editIndex = computed(() => (isNew.value ? null : Number(route.params.index)))
const draftIndex = () => (isNew.value ? 'new' : String(editIndex.value))
const leaveTo = `/session/${sessionId}/edit`
const startPos = window.history.state?.position ?? 0
const depth = () => (window.history.state?.position ?? 0) - startPos

const BAIT_TYPES = [{ v: 'naturale', k: 'natural' }, { v: 'artificiale', k: 'artificial' }, { v: 'misto', k: 'mixed' }]
const GLOSS = ['montatura', 'scorrevole', 'fissa', 'paternoster', 'amo', 'piombo', 'filo', 'terminale', 'girella']
const emptyDraft = () => ({ species: '', weightKg: null, lengthCm: null, fightMinutes: null, released: false })

const ready = ref(false)
const error = ref(null)
const saving = ref(false)
const draft = ref(emptyDraft())
const photos = ref([])
const baitSuggestions = ref([])
const extension = ref(null)       // { side, time }: allungamento della giornata applicato al salvataggio
const snapshot = ref('')
const glossOpen = ref(false)
const baitOtherOpen = ref(false)
const fixChoice = ref('extend')
const gallery = ref(null)
const searchEl = ref(null)
const same = (a, b) => !!a && !!b && String(a).toLowerCase() === String(b).toLowerCase()

const session = computed(() => store.current)
const cur = computed(() => (route.query.passo ? String(route.query.passo) : ''))
const page = computed(() => guardPage(cur.value || (isNew.value ? 'pesce' : 'foto'), draft.value))
const inSteps = computed(() => STEPS.includes(page.value) || page.value === 'cerca')
const stepN = computed(() => (page.value === 'cerca' ? 1 : stepNumber(page.value)))
const barKind = computed(() => ({ pesce: 'next', misure: 'next', foto: 'save', altro: 'save', amo: 'back', ora: 'fix', manca: 'send' })[page.value] || '')
const canNext = computed(() => canAdvance(page.value, draft.value))

const headerTitle = computed(() => ({ altro: t('fishing.more.title'), amo: t('fishing.rig.title'), ora: t('fishing.timeFix.title'), manca: t('fishing.missing.title') })[page.value] || '')
const headerSub = computed(() => ({ altro: t('fishing.more.sub'), amo: t('fishing.rig.sub'), manca: t('fishing.missing.sub') })[page.value] || '')
const measures = computed(() => measuresLine(draft.value))
const headline = computed(() => catchHeadline(draft.value.species))

// Navigazione: ogni passo è una voce della cronologia, così «Indietro» del telefono torna al passo prima.
function go(p) { router.push({ query: { ...route.query, passo: p } }) }
function back() {
  if (depth() > 0) router.back()
  else router.push(leaveTo)
}
function next() {
  if (!canNext.value) return
  if (!isNew.value) { back(); return }               // in modifica si torna al riepilogo del pesce
  go(page.value === 'pesce' ? 'misure' : 'foto')
}

// ─── Bozza sul telefono ───
const dirtyState = () => JSON.stringify([{ ...draft.value, media: undefined }, photos.value.length, extension.value])
watch(draft, d => {
  if (!ready.value) return
  if (!isNew.value && dirtyState() === snapshot.value) { clearDraft(localStorage, sessionId, draftIndex()); return }
  saveDraft(localStorage, sessionId, draftIndex(), d)
}, { deep: true })

onMounted(async () => {
  if (store.current?._id !== sessionId) await store.fetchSession(sessionId)
  const s = store.current
  if (!s) { router.replace('/sessions'); return }
  if (!isNew.value) {
    const c = s.catches?.[editIndex.value]
    if (!c) { router.replace(leaveTo); return }
    draft.value = { ...emptyDraft(), ...c }
  }
  const saved = loadDraft(localStorage, sessionId, draftIndex())
  snapshot.value = dirtyState()
  if (saved) {
    draft.value = { ...draft.value, ...saved, media: draft.value.media }
    if (isNew.value && !cur.value) router.replace({ query: { passo: resumeStep(saved) } })
  }
  ready.value = true
  loadTiles()
  try { baitSuggestions.value = await fetchBaitSuggestions() } catch { /* facoltativo */ }
})

// ─── B4: i pesci più comuni (di qui, se si sa il posto) ───
const suggested = ref([])
async function loadTiles() {
  const { lat, lng } = session.value?.location?.coords || {}
  try { suggested.value = (await fetchSuggestions({ lat, lng, region: session.value?.location?.region })).map(s => s.species).filter(Boolean) } catch { suggested.value = [] }
}
const tiles = computed(() => {
  const out = []
  const add = n => { if (n && !out.some(o => same(o, n))) out.push(n) }
  const want = draft.value.species && !same(draft.value.species, t('fishing.pick.unknownName')) ? draft.value.species : ''
  suggested.value.slice(0, 5).forEach(add)
  COMMON_FISH.forEach(n => out.length < 5 && add(n[0].toUpperCase() + n.slice(1)))
  if (want && !out.some(o => same(o, want))) out.splice(out.length >= 5 ? 4 : out.length, 1, want)
  return out.slice(0, 5)
})
function choose(name, fromSearch) {
  if (!name) return
  draft.value.species = name
  query.value = ''
  if (fromSearch) {
    // da «Cerca un pesce» si torna al primo passo con il pesce scelto e si va dritti avanti
    if (isNew.value) router.replace({ query: { passo: 'misure' } }); else back()
  }
}

// ─── B5: cerca ───
const query = ref('')
const results = ref([])
const searching = ref(false)
const nameOf = r => r.commonNameIt || r.commonNameEn || r.scientificName
let searchTimer = null
watch(query, q => {
  clearTimeout(searchTimer)
  if (q.trim().length < 2) { results.value = []; searching.value = false; return }
  searching.value = true
  searchTimer = setTimeout(async () => {
    try { results.value = await searchSpecies(q) } catch { results.value = [] }
    searching.value = false
  }, 300)
})
watch(page, p => { if (p === 'ora' && ready.value && !fix.value) router.replace({ query: { passo: 'altro' } }) })
watch(page, async p => { if (p === 'cerca') { await nextTick(); searchEl.value?.focus() } })
function writeName() {
  const n = query.value.trim()
  if (n.length < 2) { searchEl.value?.focus(); return }
  choose(n, true)
}

// ─── B6: più e meno ───
const numText = key => computed({
  get: () => (draft.value[key] == null || Number.isNaN(draft.value[key]) ? '' : String(draft.value[key]).replace('.', ',')),
  set: v => { const n = parseFloat(String(v).replace(',', '.')); draft.value[key] = Number.isFinite(n) && n >= 0 ? n : null }
})
const lenText = numText('lengthCm')
const weiText = numText('weightKg')
function bump(key, delta, opts) {
  draft.value[key] = stepValue(draft.value[key], delta, { ...opts, min: 0 })
  if (draft.value[key] === 0) draft.value[key] = null
}

// ─── B7: foto ───
const savedMedia = computed(() => visibleMedia(draft.value.media))
const canDeleteMedia = computed(() => !isNew.value && isAuthor(session.value, auth.user?._id || auth.user?.id))
const viewerMeta = computed(() => {
  const d = draft.value, s = session.value
  const date = s?.date ? new Date(s.date).toLocaleDateString('it-IT', { day: 'numeric', month: 'short' }) : ''
  return { title: d.species, measures: measuresLine(d), when: [date, d.time, s?.location?.name].filter(Boolean).join(' · ') }
})
const pendingPreviews = ref([])
watch(photos, list => {
  pendingPreviews.value.forEach(p => URL.revokeObjectURL(p.url))
  pendingPreviews.value = list.map((f, i) => ({ key: `${f.name}-${f.size}-${i}`, url: URL.createObjectURL(f), type: f.type?.startsWith('video') ? 'video' : 'photo', caption: '' }))
})
onBeforeUnmount(() => { pendingPreviews.value.forEach(p => URL.revokeObjectURL(p.url)); clearTimeout(searchTimer) })
const removePending = i => { photos.value = photos.value.filter((_, k) => k !== i) }
function pickPhotos(e) { const files = [...e.target.files]; e.target.value = ''; photos.value = [...photos.value, ...files] }
async function removeSaved(m) {
  const c = draft.value
  if (!online.value || !c._id || !m._id) return
  if (!(await confirmDialog(t('catchGallery.deleteConfirm'), { title: t('catchGallery.deleteTitle'), confirmLabel: t('common.delete') }))) return
  try { await api.delete(`/media/${sessionId}/catch/${c._id}/${m._id}`) } catch { toast(t('catchGallery.deleteFailed'), { type: 'error' }); return }
  draft.value = { ...c, media: (c.media || []).filter(x => x._id !== m._id) }
  const sc = store.current?.catches?.[editIndex.value]
  if (sc) sc.media = (sc.media || []).filter(x => x._id !== m._id)
}

// ─── B8: esche ───
const baitChips = computed(() => {
  const base = ['Gambero', 'Verme', 'Sarda', 'Finta']
  const out = []
  ;[...baitSuggestions.value.slice(0, 3), ...base].forEach(b => { if (b && !out.some(o => same(o, b))) out.push(b) })
  return out.slice(0, 4)
})
const baitOther = computed(() => baitOtherOpen.value || (!!draft.value.baitUsed && !baitChips.value.some(b => same(b, draft.value.baitUsed))))
// B11: tipi di montatura; un valore scritto in altro modo resta com'è
const rigTypes = computed(() => {
  const base = [{ v: 'scorrevole', l: t('fishing.rig.sliding') }, { v: 'fissa', l: t('fishing.rig.fixed') }, { v: 'paternoster', l: t('fishing.rig.paternoster') }]
  const v = draft.value.rigType
  return v && !base.some(o => same(o.v, v)) ? [...base, { v, l: v }] : base
})

// ─── Ora fuori dalla giornata (B12) ───
const windowCheck = computed(() => checkCatchTime(session.value, draft.value.time))
const extended = computed(() => !!extension.value && extension.value.time === draft.value.time && extension.value.side === windowCheck.value.side)
const blocked = computed(() => windowCheck.value.ok === false && !extended.value)
const fix = computed(() => timeFixOptions(windowCheck.value))
const windowMessage = computed(() => windowCheck.value.side === 'before'
  ? t('catchPage.outsideBefore', { time: windowCheck.value.time, start: session.value?.startTime })
  : t('catchPage.outsideAfter', { time: windowCheck.value.time, end: session.value?.endTime }))
async function confirmFix() {
  if (fixChoice.value === 'extend' && fix.value) {
    extension.value = { side: fix.value.side, time: fix.value.time }
    await save(false)
  } else {
    extension.value = null
    router.replace({ query: { passo: 'altro' } })
    await nextTick()
    const el = document.getElementById('catch-time'); el?.focus(); el?.scrollIntoView?.({ block: 'center' })
  }
}

// ─── B13: manca un pesce ───
const missingName = ref('')
const missingNote = ref('')
const sending = ref(false)
watch(page, p => { if (p === 'manca' && !missingName.value) missingName.value = query.value.trim() })
async function sendMissing() {
  const n = missingName.value.trim()
  if (n.length < 2 || sending.value) return
  sending.value = true
  try { await reportMissingSpecies(n, missingNote.value.trim()); toast(t('fishing.missing.sent'), { type: 'success' }) }
  catch { toast(t('fishing.missing.failed'), { type: 'warning' }) }
  sending.value = false
  draft.value.species = n
  missingName.value = ''; missingNote.value = ''
  if (isNew.value) router.replace({ query: { passo: 'misure' } }); else back()
}

// ─── Salvataggio ───
function cleanDraft() {
  const out = { ...draft.value, species: draft.value.species.trim() }
  for (const k of Object.keys(out)) if (out[k] === '' || out[k] === null || Number.isNaN(out[k])) delete out[k]
  if (draft.value.baitType === '') out.baitType = ''
  return out
}
const snapshotOf = s => ({ catches: JSON.parse(JSON.stringify(s?.catches || [])), startTime: s?.startTime, endTime: s?.endTime })
function leaveAfterSave(kind, catchId, previous) {
  clearDraft(localStorage, sessionId, draftIndex())
  if (session.value?.status === 'ongoing') { router.replace(leaveTo); return }
  setLastCatchChange({ sessionId, catchId, previous, kind })
  router.replace(`/session/${sessionId}`)
}
async function persist(payload) {
  error.value = null
  const result = await store.updateSession(sessionId, payload)
  if (!result) error.value = store.error || 'error'
  return result
}
async function save(another) {
  if (!draft.value.species?.trim() || saving.value) return
  if (blocked.value) { go('ora'); return }
  saving.value = true
  const previous = snapshotOf(store.current)
  const current = store.current?.catches || []
  const entry = cleanDraft()
  const index = isNew.value ? current.length : editIndex.value
  const list = isNew.value ? [...current, entry] : current.map((c, i) => (i === index ? { ...c, ...entry } : c))
  const payload = { catches: list }
  if (extension.value && extended.value) payload[extension.value.side === 'before' ? 'startTime' : 'endTime'] = extension.value.time

  const result = await persist(payload)
  if (!result) { saving.value = false; return }

  const saved = result.catches?.[index]
  if (photos.value.length) {
    if (saved?._id && !result._pending) {
      await store.uploadCatchMedia(sessionId, saved._id, photos.value)
      await store.fetchSession(sessionId)
    } else {
      toast(t('session.ongoing.photosOffline'), { type: 'warning' })
    }
  }
  saving.value = false
  if (result._pending) toast(t('fishing.day.offlineSaved'), { type: 'info' })

  if (another) {
    toast(t('session.ongoing.fishSaved'), { type: 'success' })
    clearDraft(localStorage, sessionId, 'new')
    draft.value = emptyDraft(); photos.value = []; extension.value = null
    snapshot.value = dirtyState()
    window.scrollTo({ top: 0 })
    router.replace({ params: { ...route.params, index: 'new' }, query: { passo: 'pesce' } })
  } else {
    leaveAfterSave(isNew.value ? 'added' : 'updated', saved?._id, previous)
  }
}
async function remove() {
  if (!(await confirmDialog(t('catchPage.deleteConfirm'), { title: t('catchPage.deleteTitle'), confirmLabel: t('common.delete') }))) return
  saving.value = true
  const previous = snapshotOf(store.current)
  const list = (store.current?.catches || []).filter((_, i) => i !== editIndex.value)
  const result = await persist({ catches: list })
  saving.value = false
  if (result) leaveAfterSave('removed', null, previous)
}
</script>

<style scoped>
.fs-flow { min-width: 0; }
.state-center { display: flex; justify-content: center; padding: 4rem; }
.fs-flow > .fs-top { margin-bottom: 14px; }
.fs-field { display: block; min-width: 0; }
.fs-file { cursor: pointer; }
.fs-file:focus-within { outline: 3px solid rgb(var(--color-ocean-text)); outline-offset: 3px; }
.fs-banner-ok { background: var(--okb); margin: 0; }
.fs-banner-ok svg { color: var(--ok); }

.fs-radio { margin-left: auto; flex: none; width: 40px; height: 40px; border-radius: 50%; border: 3px solid var(--bd2); display: flex; align-items: center; justify-content: center; }
.fs-opt.on .fs-radio { background: var(--pb); border-color: var(--pb); color: var(--onp); }
.fs-fishycard p { margin: 0; }
.fs-fishycard :deep(b) { font-weight: 900; }
.fs-gal-hidden { display: none; }
.sr-only { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; }
</style>

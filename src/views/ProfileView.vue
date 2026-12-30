<template>
  <div>
    <!-- ───────── I1 Io: il menù con tutte le voci ───────── -->
    <template v-if="!section">
      <PageHeader :title="auth.user?.displayName || t('profile.io.me')" :subtitle="auth.user?.location?.name || ''" back />
      <div class="io">
        <div class="io-me">
          <span class="io-av big" aria-hidden="true"><img v-if="auth.user?.avatar" :src="auth.user.avatar" alt="" /><template v-else>{{ initials }}</template></span>
          <div>
            <p v-if="counts"><span class="io-num">{{ counts.sessionsCount }}</span> {{ t('profile.io.days', counts.sessionsCount) }}, <span class="io-num">{{ counts.catchesCount }}</span> {{ t('profile.io.fish', counts.catchesCount) }}</p>
            <RouterLink to="/board" class="io-btn"><Eye :size="22" aria-hidden="true" /> {{ t('profile.io.myProfile') }}</RouterLink>
          </div>
        </div>

        <ul class="io-list">
          <li><RouterLink :to="go('aspetto')" class="io-row"><span class="io-o t-pesca"><Type :size="24" aria-hidden="true" /></span><span class="io-rt"><b>{{ t('profile.io.look') }}</b><span>{{ t('profile.io.lookSub') }}</span></span><ChevronRight class="io-chev" :size="22" aria-hidden="true" /></RouterLink></li>
          <li><RouterLink to="/notifications" class="io-row"><span class="io-o t-sun"><Bell :size="24" aria-hidden="true" /></span><span class="io-rt"><b>{{ t('profile.io.alerts') }}</b><span>{{ unread ? t('profile.io.alertsUnread', unread) : t('profile.io.alertsNone') }}</span></span><ChevronRight class="io-chev" :size="22" aria-hidden="true" /></RouterLink></li>
          <li><RouterLink :to="go('privacy')" class="io-row"><span class="io-o t-sea"><Lock :size="24" aria-hidden="true" /></span><span class="io-rt"><b>{{ t('profile.io.privacy') }}</b></span><ChevronRight class="io-chev" :size="22" aria-hidden="true" /></RouterLink></li>
          <li><RouterLink to="/profile/edit" class="io-row"><span class="io-o t-amici"><Pencil :size="24" aria-hidden="true" /></span><span class="io-rt"><b>{{ t('profile.io.photoName') }}</b></span><ChevronRight class="io-chev" :size="22" aria-hidden="true" /></RouterLink></li>
          <li><RouterLink :to="go('accesso')" class="io-row"><span class="io-o t-sun"><KeyRound :size="24" aria-hidden="true" /></span><span class="io-rt"><b>{{ t('profile.io.access') }}</b></span><ChevronRight class="io-chev" :size="22" aria-hidden="true" /></RouterLink></li>
        </ul>

        <ul class="io-list">
          <li><RouterLink to="/market/mine" class="io-row"><span class="io-o t-merc"><Tag :size="24" aria-hidden="true" /></span><span class="io-rt"><b>{{ t('profile.io.selling') }}</b></span><ChevronRight class="io-chev" :size="22" aria-hidden="true" /></RouterLink></li>
          <li><RouterLink :to="go('negozio')" class="io-row"><span class="io-o t-merc"><Store :size="24" aria-hidden="true" /></span><span class="io-rt"><b>{{ t('profile.io.shop') }}</b><span>{{ t('profile.io.shopSub') }}</span></span><ChevronRight class="io-chev" :size="22" aria-hidden="true" /></RouterLink></li>
          <li><RouterLink :to="go('gusti')" class="io-row"><span class="io-o t-merc"><ShoppingBag :size="24" aria-hidden="true" /></span><span class="io-rt"><b>{{ t('profile.io.tastes') }}</b><span>{{ t('profile.io.tastesSub') }}</span></span><ChevronRight class="io-chev" :size="22" aria-hidden="true" /></RouterLink></li>
          <li><RouterLink :to="go('tutto')" class="io-row"><span class="io-o t-gior"><LayoutGrid :size="24" aria-hidden="true" /></span><span class="io-rt"><b>{{ t('profile.io.all') }}</b><span>{{ t('profile.io.allSub') }}</span></span><ChevronRight class="io-chev" :size="22" aria-hidden="true" /></RouterLink></li>
        </ul>

        <ul class="io-list">
          <li><RouterLink :to="go('telefono')" class="io-row"><span class="io-o t-amici"><Plus :size="24" aria-hidden="true" /></span><span class="io-rt"><b>{{ t('profile.io.phone') }}</b><span>{{ t('profile.io.phoneSub') }}</span></span><ChevronRight class="io-chev" :size="22" aria-hidden="true" /></RouterLink></li>
          <li><RouterLink :to="go('dati')" class="io-row"><span class="io-o t-io"><FileIcon :size="24" aria-hidden="true" /></span><span class="io-rt"><b>{{ t('profile.io.data') }}</b><span>{{ t('profile.io.dataSub') }}</span></span><ChevronRight class="io-chev" :size="22" aria-hidden="true" /></RouterLink></li>
        </ul>

        <button type="button" class="io-btn" @click="logout"><LogOut :size="22" aria-hidden="true" /> {{ t('profile.io.logout') }}</button>
      </div>
    </template>

    <!-- ───────── I2 Scritte e colori ───────── -->
    <template v-else-if="section === 'aspetto'">
      <PageHeader :title="t('profile.io.look')" :subtitle="t('profile.io.lookTry')" back="/profile" />
      <div class="io">
        <h2 class="io-h">{{ t('profile.io.howBig') }}</h2>
        <div class="io-tiles" role="radiogroup" :aria-label="t('profile.io.howBig')">
          <button v-for="o in TEXT_OPTIONS" :key="o.value" type="button" role="radio" class="io-tile" :aria-checked="theme.textSize === o.value" @click="theme.setTextSize(o.value)">
            <span class="io-aa" :style="{ fontSize: o.px + 'px' }">Aa</span>{{ t(o.label) }}
          </button>
        </div>
        <div class="io-card">
          <span class="io-mu">{{ t('profile.io.preview') }}</span>
          <b class="io-p">{{ t('profile.io.previewText') }}</b>
        </div>

        <h2 class="io-h">{{ t('profile.io.whichColors') }}</h2>
        <div class="io-tiles" role="radiogroup" :aria-label="t('profile.io.whichColors')">
          <button type="button" role="radio" class="io-tile" :aria-checked="!theme.auto && theme.mode === 'light'" @click="theme.setMode('light')"><span class="io-sw" aria-hidden="true"></span>{{ t('profile.appearance.light') }}</button>
          <button type="button" role="radio" class="io-tile" :aria-checked="!theme.auto && theme.mode === 'dark'" @click="theme.setMode('dark')"><span class="io-sw sera" aria-hidden="true"></span>{{ t('profile.appearance.dark') }}</button>
          <button type="button" role="radio" class="io-tile" :aria-checked="theme.auto" @click="theme.setAuto()"><span class="io-sw auto" aria-hidden="true"></span>{{ t('profile.io.auto') }}</button>
        </div>
        <p class="io-mu">{{ t('profile.io.autoHint') }}</p>

        <h2 class="io-h">{{ t('profile.io.motion') }}</h2>
        <div class="io-seg" role="radiogroup" :aria-label="t('profile.io.motion')">
          <button v-for="o in motionOptions" :key="o.value" type="button" role="radio" :aria-checked="motionPref === o.value" @click="pickMotion(o.value)">{{ t(o.label) }}</button>
        </div>
        <p class="io-mu">{{ t('profile.io.motionHint') }}</p>
        <MotionDebug />
      </div>
    </template>

    <!-- ───────── I9 Quali avvisi? ───────── -->
    <template v-else-if="section === 'notifications'">
      <PageHeader :title="t('profile.io.whichAlerts')" :subtitle="t('profile.io.whichAlertsSub')" back="/profile" :fishy="false" />
      <form id="notifications" class="io io-bar-pad" @submit.prevent="saveNotifications">
        <ul class="io-list">
          <li v-for="item in notificationItems" :key="item.key" class="io-yrow">
            <span class="io-rt"><b>{{ t(`profile.io.n_${item.key}`) }}</b><span v-if="item.sub">{{ t(`profile.io.n_${item.key}_sub`) }}</span></span>
            <IoYesNo v-model="notifForm[item.key]" :label="t(`profile.io.n_${item.key}`)" />
          </li>
        </ul>
        <p class="io-tip sea"><Bell :size="22" aria-hidden="true" />{{ t('profile.io.alertsAlways') }}</p>
        <p v-if="notifError" class="io-err" role="alert">{{ notifError }}</p>
        <div class="io-bar"><div class="io-bar-in">
          <button type="submit" class="io-main" :disabled="savingNotif"><Check :size="26" aria-hidden="true" /> {{ savingNotif ? t('profile.account.saving') : t('common.save') }}</button>
        </div></div>
      </form>
    </template>

    <!-- ───────── I4 Chi vede le mie cose ───────── -->
    <template v-else-if="section === 'privacy'">
      <PageHeader :title="t('profile.io.privacy')" back="/profile" />
      <div id="privacy" class="io">
        <h2 class="io-h">{{ t('profile.io.newOnes') }}</h2>
        <div class="io-list-gap" role="radiogroup" :aria-label="t('profile.io.newOnes')">
          <button v-for="o in VISIBILITY" :key="o.value" type="button" role="radio" class="io-choice" :aria-checked="defaultVisibility === o.value" :disabled="savingAccount" @click="pickVisibility(o.value)">
            <span class="io-o" :class="o.tone"><component :is="o.icon" :size="24" aria-hidden="true" /></span>
            <span class="io-rt"><b>{{ t(o.label) }}</b><span v-if="o.sub">{{ t(o.sub) }}</span></span>
            <span class="io-radio" aria-hidden="true"><Check v-if="defaultVisibility === o.value" :size="22" :stroke-width="3" /></span>
          </button>
        </div>
        <div class="io-card io-yrow">
          <span class="io-rt"><b>{{ t('profile.io.canWrite') }}</b><span>{{ t('profile.io.canWriteSub') }}</span></span>
          <IoYesNo v-model="marketMessages" :label="t('profile.io.canWrite')" @update:model-value="saveMarketMessages" />
        </div>
        <p class="io-tip sea"><MapPin :size="22" aria-hidden="true" />{{ t('profile.io.zoneOnly') }}</p>
        <p v-if="accountSaved" class="io-ok" role="status">{{ t('profile.io.saved') }}</p>
        <p v-if="accountError" class="io-err" role="alert">{{ accountError }}</p>
      </div>
    </template>

    <!-- ───────── I10 Password ed email ───────── -->
    <template v-else-if="section === 'accesso'">
      <PageHeader :title="t('profile.io.access')" back="/profile" />
      <div class="io">
        <p v-if="!features.passwordAuthEnabled" class="io-tip"><Lock :size="22" aria-hidden="true" />{{ t('profile.credentials.disabled') }}</p>

        <form v-if="features.passwordAuthEnabled && auth.user?.hasPassword" class="io" @submit.prevent="savePassword">
          <h2 class="io-h">{{ t('profile.credentials.passwordTitle') }}</h2>
          <div class="io-field">
            <label class="io-lab" for="pw-cur">{{ t('profile.io.pwNow') }}</label>
            <PasswordInput id="pw-cur" v-model="pwForm.currentPassword" required autocomplete="current-password" />
          </div>
          <div class="io-field">
            <label class="io-lab" for="pw-new">{{ t('profile.io.pwNew') }}</label>
            <PasswordInput id="pw-new" v-model="pwForm.newPassword" required :placeholder="t('register.io.passwordPlaceholder')" autocomplete="new-password" />
          </div>
          <p v-if="pwError" class="io-err" role="alert">{{ pwError }}</p>
          <p v-if="pwSaved" class="io-ok" role="status">{{ t('profile.credentials.passwordUpdated') }}</p>
          <button type="submit" class="io-main" :disabled="savingPw"><Check :size="26" aria-hidden="true" /> {{ savingPw ? t('profile.account.saving') : t('profile.io.changePassword') }}</button>
        </form>
        <p v-else-if="features.passwordAuthEnabled" class="io-mu">{{ t('profile.credentials.oauthOnly') }}</p>

        <form v-if="features.passwordAuthEnabled" class="io" @submit.prevent="saveEmail">
          <h2 class="io-h">{{ t('profile.credentials.emailTitle') }}</h2>
          <ul class="io-kv-list"><li class="io-kv"><span>{{ t('profile.io.emailNow') }}</span><b>{{ auth.user?.email }}</b></li></ul>
          <p v-if="auth.user?.pendingEmail" class="io-tip ok"><Mail :size="22" aria-hidden="true" />{{ t('profile.credentials.pendingEmail', { email: auth.user.pendingEmail }) }}</p>
          <div class="io-field">
            <label class="io-lab" for="em-new">{{ t('profile.io.emailNew') }}</label>
            <input id="em-new" v-model="emailForm.newEmail" class="io-inp" type="email" required :placeholder="auth.user?.email" autocomplete="email" />
          </div>
          <div v-if="auth.user?.hasPassword" class="io-field">
            <label class="io-lab" for="em-pw">{{ t('profile.credentials.currentPassword') }}</label>
            <PasswordInput id="em-pw" v-model="emailForm.currentPassword" required autocomplete="current-password" />
          </div>
          <p v-if="emailError" class="io-err" role="alert">{{ emailError }}</p>
          <button type="submit" class="io-main" :disabled="savingEmail"><Check :size="26" aria-hidden="true" /> {{ savingEmail ? t('profile.account.saving') : t('profile.io.changeEmail') }}</button>
          <p class="io-tip sea"><Send :size="22" aria-hidden="true" />{{ emailSaved ? t('profile.credentials.emailPending') : t('profile.io.emailMsg') }}</p>
        </form>

        <h2 class="io-h">{{ t('profile.io.howIn') }}</h2>
        <ul class="io-list">
          <li class="io-row"><span class="io-o" :class="auth.user?.providers?.google ? 't-ok' : 't-sun'"><component :is="auth.user?.providers?.google ? Check : X" :size="24" aria-hidden="true" /></span><span class="io-rt"><b>Google</b><span>{{ auth.user?.providers?.google ? t('profile.io.linked') : t('profile.io.notLinked') }}</span></span></li>
          <li class="io-row"><span class="io-o" :class="auth.user?.providers?.facebook ? 't-ok' : 't-sun'"><component :is="auth.user?.providers?.facebook ? Check : X" :size="24" aria-hidden="true" /></span><span class="io-rt"><b>Facebook</b><span>{{ auth.user?.providers?.facebook ? t('profile.io.linked') : t('profile.io.notLinked') }}</span></span></li>
        </ul>
        <p class="io-mu">{{ t('profile.io.oauthNote') }}</p>
      </div>
    </template>

    <!-- ───────── I11 I miei dati e le regole (+ I12 foglio) ───────── -->
    <template v-else-if="section === 'dati'">
      <PageHeader :title="t('profile.io.data')" back="/profile" />
      <div class="io">
        <div class="io-card">
          <h2>{{ t('profile.io.copyAll') }}</h2>
          <p class="io-p">{{ t('profile.io.copyAllText') }}</p>
          <button type="button" class="io-btn" :disabled="exporting" @click="exportData"><Download :size="22" aria-hidden="true" /> {{ exporting ? t('profile.account.saving') : t('profile.io.download') }}</button>
          <p v-if="exportError" class="io-err" role="alert">{{ exportError }}</p>
        </div>
        <ul class="io-list">
          <li><RouterLink to="/privacy-policy" class="io-row"><span class="io-o t-sea"><Lock :size="24" aria-hidden="true" /></span><span class="io-rt"><b>Privacy</b><span>{{ t('profile.io.privacySub') }}</span></span><ChevronRight class="io-chev" :size="22" aria-hidden="true" /></RouterLink></li>
          <li><RouterLink to="/termini" class="io-row"><span class="io-o t-sun"><ScrollText :size="24" aria-hidden="true" /></span><span class="io-rt"><b>{{ t('profile.io.terms') }}</b><span>{{ t('profile.io.termsSub') }}</span></span><ChevronRight class="io-chev" :size="22" aria-hidden="true" /></RouterLink></li>
          <li><RouterLink to="/cookie-policy" class="io-row"><span class="io-o t-pesci"><ShieldCheck :size="24" aria-hidden="true" /></span><span class="io-rt"><b>Cookie</b><span>{{ t('profile.io.cookieSub') }}</span></span><ChevronRight class="io-chev" :size="22" aria-hidden="true" /></RouterLink></li>
        </ul>
        <button type="button" class="io-btn dg" @click="showDeleteDialog = true"><Trash2 :size="22" aria-hidden="true" /> {{ t('profile.io.deleteMe') }}</button>
      </div>

      <BottomSheet v-model="showDeleteDialog" :label="t('profile.io.deleteTitle')">
        <div class="io-sheet">
          <Fishy class="fy" expression="confused" :size="96" />
          <h2>{{ t('profile.io.deleteTitle') }}</h2>
          <p>{{ t('profile.io.deleteText') }}</p>
          <div v-if="auth.user?.hasPassword" style="text-align:left">
            <label class="io-lab" for="del-pw">{{ t('profile.credentials.currentPassword') }}</label>
            <PasswordInput id="del-pw" v-model="deletePassword" autocomplete="current-password" />
          </div>
          <p v-if="deleteError" class="io-err" role="alert">{{ deleteError }}</p>
          <button type="button" class="io-main" @click="showDeleteDialog = false"><Check :size="26" aria-hidden="true" /> {{ t('profile.io.deleteNo') }}</button>
          <button type="button" class="io-btn" :disabled="exporting" @click="exportData"><Download :size="22" aria-hidden="true" /> {{ t('profile.io.deleteCopy') }}</button>
          <button type="button" class="io-btn dg" :disabled="deleting" @click="doDeleteAccount"><Trash2 :size="22" aria-hidden="true" /> {{ deleting ? t('profile.account.saving') : t('profile.io.deleteYes') }}</button>
        </div>
      </BottomSheet>
    </template>

    <!-- ───────── I15 FishLog sul telefono ───────── -->
    <template v-else-if="section === 'telefono'">
      <PageHeader :title="t('profile.io.phoneTitle')" :subtitle="t('profile.io.phoneTitleSub')" back="/profile" />
      <div class="io">
        <h2 class="io-h">{{ t('profile.io.ifIphone') }}</h2>
        <ol class="io-steps">
          <li>{{ t('profile.io.ios1') }}</li>
          <li>{{ t('profile.io.ios2') }}</li>
          <li>{{ t('profile.io.ios3') }}</li>
        </ol>
        <h2 class="io-h">{{ t('profile.io.ifAndroid') }}</h2>
        <button type="button" class="io-main" :disabled="!canInstall || isIos" @click="install"><Plus :size="26" aria-hidden="true" /> {{ t('profile.io.addNow') }}</button>
        <p v-if="!canInstall || isIos" class="io-mu">{{ installed ? t('profile.io.alreadyInstalled') : t('profile.io.androidManual') }}</p>
        <RouterLink to="/profile" class="io-btn"><Check :size="22" aria-hidden="true" /> {{ t('profile.io.gotIt') }}</RouterLink>
      </div>
    </template>

    <!-- ───────── I16 Vedi tutto ───────── -->
    <template v-else-if="section === 'tutto'">
      <PageHeader :title="t('profile.io.all')" :subtitle="t('profile.io.allTitleSub')" tone="casa" back="/profile" />
      <div class="io">
        <RouterLink :to="startTo" class="io-main"><Fish :size="26" aria-hidden="true" /> {{ t('profile.io.start') }}</RouterLink>
        <FishyAsk />

        <h2 class="io-h">{{ t('profile.io.gFish') }}</h2>
        <ul class="io-list">
          <li v-for="r in ALL.fish" :key="r.to"><RouterLink :to="r.to" class="io-row"><span class="io-o" :class="r.tone"><component :is="r.icon" :size="24" aria-hidden="true" /></span><span class="io-rt"><b>{{ t(r.label) }}</b></span><ChevronRight class="io-chev" :size="22" aria-hidden="true" /></RouterLink></li>
        </ul>
        <h2 class="io-h">{{ t('profile.io.gFriends') }}</h2>
        <ul class="io-list">
          <li v-for="r in ALL.friends" :key="r.to"><RouterLink :to="r.to" class="io-row"><span class="io-o" :class="r.tone"><component :is="r.icon" :size="24" aria-hidden="true" /></span><span class="io-rt"><b>{{ t(r.label) }}</b></span><ChevronRight class="io-chev" :size="22" aria-hidden="true" /></RouterLink></li>
        </ul>
        <h2 class="io-h">{{ t('profile.io.gMarket') }}</h2>
        <ul class="io-list">
          <li v-for="r in ALL.market" :key="r.label"><RouterLink :to="r.to" class="io-row"><span class="io-o" :class="r.tone"><component :is="r.icon" :size="24" aria-hidden="true" /></span><span class="io-rt"><b>{{ t(r.label) }}</b></span><ChevronRight class="io-chev" :size="22" aria-hidden="true" /></RouterLink></li>
        </ul>
        <h2 class="io-h">{{ t('profile.io.gMe') }}</h2>
        <ul class="io-list">
          <li><RouterLink to="/notifications" class="io-row"><span class="io-o t-sun"><Bell :size="24" aria-hidden="true" /></span><span class="io-rt"><b>{{ t('profile.io.alerts') }}</b></span><ChevronRight class="io-chev" :size="22" aria-hidden="true" /></RouterLink></li>
          <li><RouterLink to="/profile" class="io-row"><span class="io-o t-pesca"><Settings :size="24" aria-hidden="true" /></span><span class="io-rt"><b>{{ t('profile.io.settings') }}</b></span><ChevronRight class="io-chev" :size="22" aria-hidden="true" /></RouterLink></li>
          <li v-if="auth.user?.role === 'admin'"><RouterLink to="/admin" class="io-row"><span class="io-o t-gare"><Shield :size="24" aria-hidden="true" /></span><span class="io-rt"><b>{{ t('profile.io.admin') }}</b></span><ChevronRight class="io-chev" :size="22" aria-hidden="true" /></RouterLink></li>
        </ul>
      </div>
    </template>

    <!-- ───────── Il mio negozio (modalità negozio del Mercatino) ───────── -->
    <template v-else-if="section === 'negozio'">
      <PageHeader :title="t('profile.io.shop')" :subtitle="t('profile.io.shopSub')" back="/profile" />
      <form class="io io-bar-pad" @submit.prevent="saveShop">
        <RouterLink to="/market/sell" class="io-btn"><Store :size="22" aria-hidden="true" /> {{ t('seller.becomeSeller') }}</RouterLink>
        <div class="io-card io-yrow">
          <span class="io-rt"><b>{{ t('profile.shop.enable') }}</b><span>{{ t('profile.shop.enableHint') }}</span></span>
          <IoYesNo v-model="shopForm.enabled" :label="t('profile.shop.enable')" @update:model-value="saveShop" />
        </div>
        <template v-if="shopForm.enabled">
          <p class="io-tip" :class="verificationTone"><Store :size="22" aria-hidden="true" />{{ t(`profile.shop.status.${auth.user?.shop?.verificationStatus || 'none'}`) }}</p>
          <p v-if="auth.user?.shop?.verificationStatus === 'pending'" class="io-mu">{{ t('profile.shop.pendingHint') }}</p>
          <p v-if="auth.user?.shop?.verificationStatus === 'rejected'" class="io-mu">{{ t('profile.shop.rejectedHint') }}</p>
          <div class="io-field">
            <label class="io-lab" for="shop-name">{{ t('profile.shop.nameLabel') }}</label>
            <input id="shop-name" v-model="shopForm.name" class="io-inp" type="text" />
          </div>
          <div class="io-field">
            <label class="io-lab" for="shop-desc">{{ t('profile.shop.descriptionLabel') }}</label>
            <textarea id="shop-desc" v-model="shopForm.description" class="io-inp" rows="3"></textarea>
          </div>
          <RouterLink to="/market/mine" class="io-btn"><Tag :size="22" aria-hidden="true" /> {{ t('profile.shop.myListings') }}</RouterLink>
        </template>
        <p v-if="shopError" class="io-err" role="alert">{{ shopError }}</p>
        <p v-if="shopSaved" class="io-ok" role="status">{{ t('profile.io.saved') }}</p>
        <div class="io-bar"><div class="io-bar-in">
          <button type="submit" class="io-main" :disabled="savingShop"><Check :size="26" aria-hidden="true" /> {{ t('common.save') }}</button>
        </div></div>
      </form>
    </template>

    <!-- ───────── Cosa cerco nel Mercatino ───────── -->
    <template v-else-if="section === 'gusti'">
      <PageHeader :title="t('profile.io.tastes')" :subtitle="t('profile.marketPreferences.hint')" back="/profile" :fishy="false" />
      <form class="io io-bar-pad" @submit.prevent="saveMarketPreferences">
        <div class="io-field">
          <label class="io-lab" for="mp-tech">{{ t('marketSurvey.techniqueLabel') }}</label>
          <div class="io-select">
            <select id="mp-tech" v-model="marketPrefsForm.technique">
              <option value="">{{ t('marketSurvey.techniquePlaceholder') }}</option>
              <option v-for="tch in TECHNIQUES" :key="tch.v" :value="tch.v">{{ tch.l }}</option>
            </select>
            <ChevronDown :size="22" aria-hidden="true" />
          </div>
        </div>
        <div class="io-field">
          <span class="io-lab" id="mp-cats">{{ t('marketSurvey.categoriesLabel') }}</span>
          <div class="io-seg" role="group" aria-labelledby="mp-cats">
            <button v-for="c in market.categories" :key="c" type="button" :aria-pressed="marketPrefsForm.categories.includes(c)" @click="toggleCategory(c)">{{ t(`market.categories.${c}`) }}</button>
          </div>
        </div>
        <p v-if="marketPrefsError" class="io-err" role="alert">{{ marketPrefsError }}</p>
        <p v-if="marketPrefsSaved" class="io-ok" role="status">{{ t('profile.io.saved') }}</p>
        <div class="io-bar"><div class="io-bar-in">
          <button type="submit" class="io-main" :disabled="savingMarketPrefs"><Check :size="26" aria-hidden="true" /> {{ savingMarketPrefs ? t('profile.account.saving') : t('common.save') }}</button>
        </div></div>
      </form>
    </template>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onBeforeUnmount, watch } from 'vue'
import { useRouter, useRoute, RouterLink } from 'vue-router'
import { useI18n } from 'vue-i18n'
import {
  Eye, Type, Bell, Lock, Pencil, KeyRound, Tag, LayoutGrid, Plus, File as FileIcon, LogOut, ChevronRight, ChevronDown, Check, X, Download, Trash2,
  ScrollText, ShieldCheck, Store, ShoppingBag, Mail, Send, MapPin, Users, Fish, Settings, Shield, Calendar, Sun, Globe, BookOpen, Trophy, Flag,
  BarChart3, MessageSquare, Heart, UserRound
} from 'lucide-vue-next'
import PageHeader from '../components/PageHeader.vue'
import PasswordInput from '../components/PasswordInput.vue'
import IoYesNo from '../components/io/IoYesNo.vue'
import FishyAsk from '../components/FishyAsk.vue'
import Fishy from '../components/Fishy.vue'
import BottomSheet from '../components/motion/BottomSheet.vue'
import MotionDebug from '../components/motion/MotionDebug.vue'
import { setMotionPreference } from '../components/motion/motion.js'
import { useAuthStore } from '../stores/auth.js'
import { useFeaturesStore } from '../stores/features.js'
import { useMarketStore } from '../stores/market.js'
import { useThemeStore } from '../stores/theme.js'
import { useNotificationStore } from '../stores/notifications.js'
import { useSessionStore } from '../stores/sessions.js'
import { useInstallPrompt } from '../composables/useInstallPrompt.js'
import { firstLetter } from '../utils/initials.js'
import api from '../utils/api.js'
import '../assets/io-simple.css'

const { t } = useI18n()
const auth = useAuthStore()
const features = useFeaturesStore()
const theme = useThemeStore()
const market = useMarketStore()
const notifStore = useNotificationStore()
const sessions = useSessionStore()
const router = useRouter()
const route = useRoute()
const { canInstall, isIos, install } = useInstallPrompt()
const installed = computed(() => !canInstall.value && !isIos.value && window.matchMedia?.('(display-mode: standalone)').matches)

// Le pagine di Io stanno tutte su /profile e si distinguono dal «?section=» (la rotta non cambia): niente da aggiungere al router.
const section = computed(() => String(route.query.section || ''))
const go = s => ({ path: '/profile', query: { section: s } })
const initials = computed(() => firstLetter(auth.user?.displayName || auth.user?.email))
const unread = computed(() => notifStore.unreadCount)

// Le pagine con il bottone «Salva» fisso in basso nascondono la barra di navigazione
const SAVE_BAR = ['notifications', 'negozio', 'gusti']
watch(section, s => document.documentElement.classList.toggle('no-bottom-nav', SAVE_BAR.includes(s)), { immediate: true })
onBeforeUnmount(() => document.documentElement.classList.remove('no-bottom-nav'))

// ── I1: numeri accanto alla foto ──
const counts = ref(null)
onMounted(async () => {
  if (!market.categories.length) market.fetchCategories()
  notifStore.fetchUnreadCount()
  try { counts.value = (await api.get('/users/me/stats')).data } catch { counts.value = null }
  if (!sessions.ongoing && sessions.fetchOngoing) { try { await sessions.fetchOngoing() } catch { /* accessorio */ } }
})

// ── I2: scritte, colori, disegni ──
const TEXT_OPTIONS = [
  { value: 'normal', label: 'profile.io.sizeNormal', px: 22 },
  { value: 'large', label: 'profile.io.sizeLarge', px: 30 },
  { value: 'xlarge', label: 'profile.io.sizeXLarge', px: 38 }
]
// «I disegni si muovono?»: Sì = animazioni complete, No = ridotte, «Come il telefono» = automatico
const motionOptions = [
  { value: 'auto', label: 'profile.io.motionAuto' },
  { value: 'full', label: 'profile.io.motionYes' },
  { value: 'reduce', label: 'profile.io.motionNo' }
]
const motionPref = ref((() => { try { return localStorage.getItem('fishlog.motion') || 'auto' } catch { return 'auto' } })())
function pickMotion(v) { motionPref.value = v; setMotionPreference(v) }

// ── I4: chi vede le mie cose ──
const VISIBILITY = [
  { value: 'private', icon: Lock, tone: 't-sun', label: 'profile.io.vPrivate', sub: 'profile.io.vPrivateSub' },
  { value: 'users', icon: Heart, tone: 't-amici', label: 'profile.io.vFriends', sub: '' },
  { value: 'group', icon: Users, tone: 't-sea', label: 'profile.io.vGroups', sub: '' },
  { value: 'public', icon: Eye, tone: 't-gare', label: 'profile.io.vAll', sub: '' }
]
const defaultVisibility = ref(auth.user?.defaultVisibility || 'public')
const marketMessages = ref(auth.user?.marketMessagesFromStrangers !== false)
const savingAccount = ref(false)
const accountError = ref('')
const accountSaved = ref(false)
function flashSaved() { accountSaved.value = true; setTimeout(() => { accountSaved.value = false }, 2000) }
async function pickVisibility(v) {
  const prev = defaultVisibility.value
  defaultVisibility.value = v
  accountError.value = ''
  savingAccount.value = true
  try { await auth.updateProfile({ defaultVisibility: v }); flashSaved() }
  catch (e) { defaultVisibility.value = prev; accountError.value = e.response?.data?.error || t('common.error') }
  finally { savingAccount.value = false }
}
async function saveMarketMessages() {
  accountError.value = ''
  try { await auth.updateProfile({ marketMessagesFromStrangers: marketMessages.value }); flashSaved() }
  catch { marketMessages.value = !marketMessages.value; accountError.value = t('common.error') }
}

// ── I10: password ed email ──
const pwForm = ref({ currentPassword: '', newPassword: '' })
const savingPw = ref(false)
const pwError = ref('')
const pwSaved = ref(false)
async function savePassword() {
  pwError.value = ''; pwSaved.value = false; savingPw.value = true
  try {
    await auth.changePassword(pwForm.value.currentPassword, pwForm.value.newPassword)
    pwSaved.value = true
    pwForm.value = { currentPassword: '', newPassword: '' }
  } catch (e) { pwError.value = e.response?.data?.error || t('common.error') }
  finally { savingPw.value = false }
}
const emailForm = ref({ newEmail: '', currentPassword: '' })
const savingEmail = ref(false)
const emailError = ref('')
const emailSaved = ref(false)
async function saveEmail() {
  emailError.value = ''; emailSaved.value = false
  if (!emailForm.value.newEmail) { emailError.value = t('profile.credentials.emailRequired'); return }
  savingEmail.value = true
  try {
    await auth.changeEmail(emailForm.value.newEmail, emailForm.value.currentPassword)
    emailSaved.value = true
    emailForm.value = { newEmail: '', currentPassword: '' }
  } catch (e) { emailError.value = e.response?.data?.error || t('common.error') }
  finally { savingEmail.value = false }
}

// ── I9: avvisi per email ──
const notificationItems = [
  { key: 'emailChatMessages', sub: true },
  { key: 'emailComments', sub: true },
  { key: 'emailLikes', sub: false },
  { key: 'emailFriendRequests', sub: false }
]
const notifForm = ref(Object.fromEntries(notificationItems.map(({ key }) => [key, auth.user?.notificationPreferences?.[key] !== false])))
const notifError = ref('')
const savingNotif = ref(false)
async function saveNotifications() {
  notifError.value = ''
  savingNotif.value = true
  try {
    await auth.updateNotificationPreferences(notifForm.value)
    router.push('/profile')
  } catch (e) {
    notifError.value = e.response?.data?.error || t('common.error')
    await auth.fetchMe()
    notifForm.value = Object.fromEntries(notificationItems.map(({ key }) => [key, auth.user?.notificationPreferences?.[key] !== false]))
  } finally { savingNotif.value = false }
}

// ── Negozio ──
const verificationTone = computed(() => ({ verified: 'ok', pending: '', rejected: 'dg', none: '' }[auth.user?.shop?.verificationStatus || 'none']))
const shopForm = ref({ enabled: auth.user?.shop?.enabled || false, name: auth.user?.shop?.name || '', description: auth.user?.shop?.description || '' })
const savingShop = ref(false)
const shopError = ref('')
const shopSaved = ref(false)
async function saveShop() {
  shopError.value = ''; shopSaved.value = false; savingShop.value = true
  try {
    await auth.updateShop(shopForm.value)
    shopSaved.value = true
    setTimeout(() => { shopSaved.value = false }, 2000)
  } catch (e) { shopError.value = e.response?.data?.error || t('common.error') }
  finally { savingShop.value = false }
}

// ── Preferenze del Mercatino ──
const TECHNIQUES = [
  { v: 'surfcasting', l: 'Surfcasting' }, { v: 'feeder', l: 'Feeder' },
  { v: 'spinning', l: 'Spinning' }, { v: 'bolentino', l: 'Bolentino' },
  { v: 'mosca', l: 'Mosca' }, { v: 'altro', l: 'Altro' }
]
const marketPrefsForm = ref({ technique: auth.user?.marketPreferences?.technique || '', categories: [...(auth.user?.marketPreferences?.categories || [])] })
const savingMarketPrefs = ref(false)
const marketPrefsError = ref('')
const marketPrefsSaved = ref(false)
function toggleCategory(c) {
  const l = marketPrefsForm.value.categories
  marketPrefsForm.value.categories = l.includes(c) ? l.filter(x => x !== c) : [...l, c]
}
async function saveMarketPreferences() {
  marketPrefsError.value = ''; marketPrefsSaved.value = false; savingMarketPrefs.value = true
  try {
    await auth.updateMarketPreferences(marketPrefsForm.value)
    marketPrefsSaved.value = true
    setTimeout(() => { marketPrefsSaved.value = false }, 2000)
  } catch (e) { marketPrefsError.value = e.response?.data?.error || t('common.error') }
  finally { savingMarketPrefs.value = false }
}

// ── I11: copia dei dati (GDPR) ──
const exporting = ref(false)
const exportError = ref('')
async function exportData() {
  exportError.value = ''
  exporting.value = true
  try {
    const { data } = await api.get('/auth/me/export')
    const blob = new Blob([JSON.stringify(data, null, 2)], { type: 'application/json' })
    const url = URL.createObjectURL(blob)
    const a = document.createElement('a')
    a.href = url
    a.download = 'fishlog-dati.json'
    document.body.appendChild(a)
    a.click()
    a.remove()
    URL.revokeObjectURL(url)
  } catch (e) {
    exportError.value = e.response?.data?.error || t('common.error')
    deleteError.value = exportError.value
  } finally { exporting.value = false }
}

// ── I12: cancella il profilo ──
const showDeleteDialog = ref(false)
const deletePassword = ref('')
const deleteError = ref('')
const deleting = ref(false)
async function doDeleteAccount() {
  deleteError.value = ''
  deleting.value = true
  try {
    await auth.deleteAccount(deletePassword.value)
    router.push('/login')
  } catch (e) {
    deleteError.value = e.response?.data?.error || t('common.error')
  } finally { deleting.value = false }
}

// ── Esci: ricarica per azzerare gli store, così un altro account sullo stesso telefono non vede i dati del precedente ──
function logout() {
  auth.logout()
  window.location.assign('/login')
}

// ── I16: tutte le parti dell'app ──
const startTo = computed(() => (sessions.ongoing ? { path: `/session/${sessions.ongoing._id}/edit`, hash: '#section-catches' } : '/new'))
const ALL = computed(() => ({
  fish: [
    { to: '/sessions', icon: Calendar, tone: 't-gior', label: 'profile.io.aSessions' },
    { to: '/meteo', icon: Sun, tone: 't-sun', label: 'profile.io.aWeather' },
    { to: '/posti', icon: MapPin, tone: 't-sea', label: 'profile.io.aPlaces' },
    { to: `/utenti/${auth.user?._id}/catture`, icon: Fish, tone: 't-pesci', label: 'profile.io.aFish' },
    { to: '/stats', icon: BarChart3, tone: 't-pesci', label: 'profile.io.aNumbers' },
    { to: '/dove-ho-pescato', icon: Globe, tone: 't-pesca', label: 'profile.io.aWhere' },
    { to: '/species', icon: BookOpen, tone: 't-gior', label: 'profile.io.aSpecies' },
    { to: '/classifica', icon: Trophy, tone: 't-sun', label: 'profile.io.aLeaderboard' },
    { to: '/gare', icon: Flag, tone: 't-gare', label: 'profile.io.aContests' }
  ],
  friends: [
    { to: '/feed', icon: Users, tone: 't-amici', label: 'profile.io.aFeed' },
    { to: '/chat', icon: MessageSquare, tone: 't-sea', label: 'profile.io.aChat' },
    { to: '/friends', icon: Heart, tone: 't-amici', label: 'profile.io.aFriends' },
    { to: '/groups', icon: Users, tone: 't-gare', label: 'profile.io.aGroups' },
    { to: '/board', icon: UserRound, tone: 't-io', label: 'profile.io.myProfile' }
  ],
  market: [
    { to: '/market', icon: ShoppingBag, tone: 't-sun', label: 'profile.io.aBuy' },
    { to: '/market/mine', icon: Tag, tone: 't-merc', label: 'profile.io.selling' },
    { to: '/market', icon: Store, tone: 't-sea', label: 'profile.io.aNearShops' }
  ]
}))
</script>

<style scoped>
.io-list-gap { display: grid; gap: 12px; }
.io-kv-list { list-style: none; margin: 0; padding: 0; border-radius: 20px; background: var(--sf); border: 2px solid var(--bd); }
.io-kv { display: flex; flex-wrap: wrap; align-items: baseline; justify-content: space-between; gap: 6px 14px; min-height: 52px; padding: 12px 16px; }
.io-kv > b { font-weight: 800; text-align: right; min-width: 0; overflow-wrap: anywhere; }
.io-kv > span { color: var(--fg2); }
</style>

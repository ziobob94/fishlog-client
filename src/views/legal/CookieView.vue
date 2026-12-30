<template>
  <div class="io-pub">
    <PageHeader title="Cookie Policy" back :fishy="false" />
    <div class="io-legal">
    <div class="io-card legal-card">
      
      <p class="legal-updated">Ultimo aggiornamento: 8 settembre 2026</p>

      <h2>1. Cosa usiamo</h2>
      <p>
        FishLog non utilizza cookie di profilazione, pubblicitari o di tracciamento di terze parti.
        Utilizziamo esclusivamente lo <strong>storage locale del browser</strong> (localStorage) per far
        funzionare l'applicazione:
      </p>
      <ul>
        <li><strong>Sessione di accesso</strong> — il token che ti mantiene collegato al tuo account, così non devi effettuare il login a ogni visita.</li>
        <li><strong>Preferenza tema</strong> — se hai scelto la modalità chiara o scura.</li>
        <li><strong>Preferenze di interfaccia</strong> — ad esempio se la barra laterale è "bloccata" aperta.</li>
      </ul>
      <p>
        Questi dati sono <strong>tecnici e strettamente necessari</strong> al funzionamento del servizio:
        secondo la normativa vigente non richiedono il tuo consenso preventivo, ma abbiamo comunque il
        dovere di informarti del loro utilizzo.
      </p>

      <h2>2. Nessun tracciamento di terze parti</h2>
      <p>
        Non sono attualmente integrati strumenti di analytics, pubblicità o pixel di terze parti. Se in
        futuro dovessimo introdurne, questa pagina sarà aggiornata e — dove richiesto dalla legge — ti
        chiederemo un consenso esplicito prima di attivarli.
      </p>

      <h2>3. Come gestire lo storage locale</h2>
      <p>
        Puoi cancellare in qualsiasi momento i dati salvati nel browser dalle impostazioni del browser
        stesso ("cancella dati di navigazione" / "svuota storage del sito"). Tieni presente che cancellando
        il token di accesso verrai disconnesso da FishLog e dovrai effettuare nuovamente il login.
      </p>

      <h2>4. Ulteriori informazioni</h2>
      <p>
        Per i dettagli su come trattiamo i tuoi dati personali consulta l'
        <RouterLink to="/privacy-policy">Informativa Privacy</RouterLink>.
      </p>
    </div>
  </div>
  </div>
</template>

<script setup>
import PageHeader from '../../components/PageHeader.vue'
import '../../assets/io-simple.css'
</script>

<style scoped>
.legal-card :deep(.legal-updated), .legal-updated { color: var(--mu); font-size: .95rem; margin: 0 0 8px; }
.legal-placeholder-notice { background: var(--sunb); color: var(--fg); font-weight: 700; border-radius: 16px; padding: 12px 14px; line-height: 1.4; margin: 0 0 12px; }
</style>

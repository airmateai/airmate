-- Seguridad Supabase (AIRMATE 1) · 3-dic-2026
-- Cierra tablas que cualquiera podía leer o cambiar con la clave pública de las webs.
-- No toca clients ni web_requests (necesitan cambiar código antes). Se puede repetir.

-- 1) Tablas que ninguna web usa: solo el servidor (service_role) puede tocarlas.
alter table if exists wa_conversations enable row level security;
alter table if exists conversations     enable row level security;
alter table if exists contracts         enable row level security;

-- 2) Costa Norte · bloqueos de horario: la web de reservas solo los LEE; el panel (sesión iniciada) los gestiona.
alter table cn_bloqueos_horario enable row level security;
drop policy if exists "cn_bloqueos_leer" on cn_bloqueos_horario;
create policy "cn_bloqueos_leer" on cn_bloqueos_horario for select to anon, authenticated using (true);
drop policy if exists "cn_solo_costa_norte_cn_bloqueos_horario" on cn_bloqueos_horario;
create policy "cn_solo_costa_norte_cn_bloqueos_horario" on cn_bloqueos_horario for all to authenticated
  using ((auth.jwt() ->> 'business_slug') = 'costa-norte')
  with check ((auth.jwt() ->> 'business_slug') = 'costa-norte');

-- 3) Costa Norte · grupos de clase: la web de reservas los LEE y CREA uno al reservar; borrar/cambiar solo el panel.
alter table cn_grupos_horario enable row level security;
drop policy if exists "cn_grupos_leer" on cn_grupos_horario;
create policy "cn_grupos_leer" on cn_grupos_horario for select to anon, authenticated using (true);
drop policy if exists "cn_grupos_crear_web" on cn_grupos_horario;
create policy "cn_grupos_crear_web" on cn_grupos_horario for insert to anon
  with check (business_slug = 'costa-norte');
drop policy if exists "cn_solo_costa_norte_cn_grupos_horario" on cn_grupos_horario;
create policy "cn_solo_costa_norte_cn_grupos_horario" on cn_grupos_horario for all to authenticated
  using ((auth.jwt() ->> 'business_slug') = 'costa-norte')
  with check ((auth.jwt() ->> 'business_slug') = 'costa-norte');

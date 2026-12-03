-- Seguridad Supabase (AIRMATE 1) · 3-dic-2026 · parte 2: clients y web_requests
-- Ejecutar DESPUÉS de subir el panel.html nuevo (login por función). Se puede repetir.
create extension if not exists pgcrypto with schema extensions;

-- 1) Contraseñas de clients: se guardan cifradas (bcrypt), nunca más en texto.
update clients set password = extensions.crypt(password, extensions.gen_salt('bf'))
  where password is not null and password !~ '^\$2[aby]\$';

-- 2) Login del panel: comprueba la contraseña en el servidor y devuelve el cliente SIN la contraseña.
create or replace function airmate_login(p_email text, p_pass text)
returns jsonb language sql stable security definer set search_path = public as $$
  select to_jsonb(c) - 'password' from clients c
  where lower(c.email) = lower(p_email) and c.password is not null
    and c.password = extensions.crypt(p_pass, c.password)
  limit 1;
$$;
create or replace function airmate_cliente_nombre(p_id text)
returns text language sql stable security definer set search_path = public as $$
  select name from clients where id::text = p_id limit 1;
$$;
grant execute on function airmate_login(text, text) to anon, authenticated;
grant execute on function airmate_cliente_nombre(text) to anon, authenticated;

-- 3) clients cerrada: solo el servidor (webhook de Stripe con service_role) la toca.
alter table clients enable row level security;
revoke all on clients from anon, authenticated;

-- 4) web_requests: las webs solo pueden ENVIAR solicitudes; leerlas o cambiarlas, solo con sesión iniciada.
do $$ declare p record; begin
  for p in select policyname from pg_policies where schemaname = 'public' and tablename = 'web_requests' loop
    execute format('drop policy %I on web_requests', p.policyname);
  end loop;
end $$;
alter table web_requests enable row level security;
revoke all on web_requests from anon;
grant insert on web_requests to anon;
grant select, insert, update on web_requests to authenticated;
create policy "web_requests_enviar" on web_requests for insert to anon, authenticated with check (true);
create policy "web_requests_ver_con_sesion" on web_requests for select to authenticated using (true);
create policy "web_requests_editar_con_sesion" on web_requests for update to authenticated using (true) with check (true);

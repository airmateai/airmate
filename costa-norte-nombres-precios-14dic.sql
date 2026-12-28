-- Costa Norte · 14-dic-2026 (llamada con Lorena)
-- 1) Nombres de los 20 apartamentos iguales que en Avirato/Booking
-- 2) Web al precio de Lorena, sin recargo ni descuentos (solo el surf camp lleva descuento)
-- Ejecutar en Supabase → SQL Editor. Se puede repetir.

-- 1) NOMBRES · 15-dic Lorena: Bajo D = con terraza, Bajo C = planta baja (2 hab.) → Bajo F = el otro con terraza (SES: D y F de 1 hab., C de 2)
update cn_apt_unidades u set nombre = v.nuevo
from (values
 (36,'Bajo terraza 1','Bajo 1 COSTANORTE terraza'),
 (36,'Bajo terraza 2','Bajo 2 COSTANORTE terraza'),
 (36,'Bajo terraza 3','Bajo 3 COSTANORTE terraza'),
 (36,'Bajo terraza 4','Bajo 4 COSTANORTE terraza'),
 (36,'Bajo terraza 5','Bajo 5 COSTANORTE terraza'),
 (36,'Bajo terraza 6','Bajo 6 COSTANORTE terraza'),
 (39,'Bajo 1','Bajo 7 COSTANORTE'),
 (39,'Bajo 2','Bajo 8 COSTANORTE'),
 (44,'1 dormitorio A','Apart 1 dorm surfing II'),
 (44,'1 dormitorio B','Apart 2 dorm surf II'),
 (44,'1 dormitorio C','Apart 3 1 dorm surf II'),
 (47,'Estándar','Apart estándar 1 dorm surf II'),
 (31,'Terraza 1','Bajo D COSTANORTE'),
 (31,'Terraza 2','Bajo F COSTANORTE'),
 (34,'Planta baja','Bajo C COSTANORTE'),
 (28,'Piso','Piso 1C COSTANORTE'),
 (46,'Loft 1','Loft 1 surf II'),
 (46,'Loft 2','Loft 2 surf II'),
 (48,'Estudio 1','Estudio 1 surf II'),
 (48,'Estudio 2','Estudio 2 surf II')
) as v(tipo_id, viejo, nuevo)
where u.tipo_id = v.tipo_id and u.nombre = v.viejo;

-- 2) PRECIOS: web = precio del panel tal cual (sin +5 %); surf camp mantiene sus descuentos
insert into cn_config (clave, valor) values ('descuentos', '{"web_recargo_pct":0}')
on conflict (clave) do update set valor = cn_config.valor || '{"web_recargo_pct":0}'::jsonb;

-- Código de descuento público fuera (se puede reactivar en el panel)
update cn_apt_codigos set activo = false where codigo = 'COSTANORTE5';

-- 3) BAJO D BLOQUEADO (vive Lorena, contrato hasta fin de 2027): de hoy al 1-ene-2028
insert into cn_apt_reservas (tipo_id, unidad_id, entrada, salida, estado, origen, nombre, notas)
select u.tipo_id, u.id, date '2026-12-15', date '2028-01-01', 'bloqueo', 'otro', 'Bloqueado', 'Vivienda de Lorena (contrato 2027)'
from cn_apt_unidades u
where u.nombre = 'Bajo D COSTANORTE'
  and not exists (select 1 from cn_apt_reservas r where r.unidad_id = u.id and r.estado = 'bloqueo' and r.salida = date '2028-01-01');

-- Comprobación
select t.nombre tipo, u.nombre apartamento from cn_apt_unidades u join cn_apt_tipos t on t.id = u.tipo_id order by t.orden, u.nombre;
select cn_descuentos();

# Guiones de lectura — lote v2 (75 diálogos)

Formato: `## <id> | <fraud|benign|benign_hard> | <escenario> | risk_turn=<n|none>`.
`A` = quien llama, `B` = quien recibe. `risk_turn` es el número de turno (desde 1) en el
que la intención de fraude se vuelve evidente; `none` en llamadas legítimas.
`benign_hard` son llamadas legítimas que mencionan temas sensibles sin pedirlos.
Leer con naturalidad, sin actuar de más. Cada persona lee un rol y luego se intercambian.

## d051 | fraud | esim_activation | risk_turn=5
A: Buenas noches, le habla Fabiola Cárdenas, asesora de portabilidad de la operadora móvil.
B: Buenas noches. ¿Es sobre el reclamo que dejé por la señal?
A: Justamente. Su chip físico quedará obsoleto el viernes y migraremos su línea a un chip virtual sin costo.
B: Ah, ¿y qué tengo que hacer yo?
A: Le llegará un mensaje con un código de seis cifras; dícteme ese número para vincular el chip virtual a su celular.
B: ¿El código no lo tengo que escribir yo misma en el teléfono?
A: Normalmente sí, pero el sistema está saturado y desde aquí la activación es instantánea.
B: Ya me llegó algo, dice que no lo comparta con nadie, ni con empleados de la empresa.
A: Ese aviso es automático, señora, no se preocupe, yo soy personal autorizado.
B: Prefiero acercarme a la tienda del centro comercial con mi documento. Hasta luego.

## d052 | benign | farm_harvest | risk_turn=none
A: Compadre Eusebio, ¿cómo amaneciste? Te llamo por la cosecha de papa nativa.
B: Bien, Teodoro, aquí regando la chacra de habas. ¿Ya está lista tu papa?
A: Casi. Las plantas ya se secaron y el sábado empezamos a escarbar en la ladera de arriba.
B: ¿Necesitas gente? Mis sobrinos están de vacaciones y quieren ganarse unas monedas.
A: Sí, me faltan cuatro peones. Pago treinta y cinco soles el jornal, con almuerzo y chicha.
B: Perfecto. ¿Llevan sus propias lampas o tú tienes herramientas?
A: Tengo picos y costales, pero que traigan sombrero porque el sol quema fuerte en la altura.
B: Les aviso esta noche. ¿A qué hora los recoges en la carretera?
A: A las seis y media, en la curva del eucalipto grande, con la camioneta.
B: Listo, ahí estarán puntuales. Saludos a la comadre Felícitas.

## d053 | fraud | airline_refund | risk_turn=6
A: Buenas tardes, ¿hablo con el señor Wilfredo Aguirre? Le llamamos del área de reembolsos de la aerolínea.
B: Sí, soy yo. Mi vuelo a Tarapoto se canceló la semana pasada.
A: Exacto, lamentamos el inconveniente. Le corresponde una devolución de seiscientos cuarenta soles más una compensación.
B: Qué bueno, pensé que me iban a dar solo un vale.
A: No, en su caso procede el reembolso completo porque la cancelación fue por mantenimiento de la aeronave.
A: Para depositarle, ingrese a la aplicación de su banco y acepte una transferencia de prueba con la clave que le enviaré.
B: Espere, ¿aceptar con una clave? Eso suena a que yo le estaría enviando dinero a usted.
A: No, señor, es un procedimiento de validación inverso, se anula en unos minutos.
B: Mejor reviso el estado del reembolso en la página de la aerolínea con mi código de reserva.

## d054 | fraud | hotel_booking | risk_turn=8
A: Buen día, le saludamos de la recepción del hotel Mirador del Lago, en Puno.
B: Hola, sí, tengo una reserva para el feriado largo, dos noches.
A: Así es, habitación matrimonial con vista a la bahía y desayuno buffet incluido.
B: Perfecto. ¿Hay algún cambio? Íbamos a llegar en el bus nocturno.
A: Ningún cambio. Le recomendamos el paseo en lancha a las islas flotantes, sale a las ocho.
B: Ay, qué lindo, mi esposa quería conocerlas. ¿Se reserva con ustedes?
A: Sí, lo coordinamos en recepción. Solo un detalle con su garantía.
A: El cargo previo a su tarjeta fue rechazado; necesito el número completo, el vencimiento y el código de seguridad para reintentar.
B: Qué raro, yo reservé por la plataforma y ya me cobraron el total.
A: La plataforma tuvo una falla, por eso le llamamos directamente.
B: Voy a revisar el mensaje dentro de la plataforma. Si hay un problema, ellos me lo dirán ahí.

## d055 | benign_hard | pharmacy_refill | risk_turn=none
A: Buenas tardes, le llamamos de la botica del barrio. Ya llegó la insulina que encargó la semana pasada.
B: ¡Qué alivio! A mi papá le quedaban solo dos lapiceros.
A: Le guardamos tres cajas en la refrigeradora. Puede recogerlas hasta el sábado.
B: ¿Puedo pagar ahora por teléfono con la tarjeta para no hacer cola?
A: No, señora, por seguridad nunca tomamos datos de tarjetas por teléfono. Pague en caja cuando venga.
B: Entendido. ¿Necesito traer la receta otra vez?
A: Sí, la receta vigente del endocrinólogo y su documento. Y traiga un cooler pequeño con hielo.
B: Muy bien. ¿Hasta qué hora atienden?
A: Hasta las diez de la noche, y los domingos hasta el mediodía.
B: Gracias, señorita, paso mañana temprano.

## d056 | fraud | concert_tickets | risk_turn=3
A: Hola, vi tu publicación en el grupo de fanáticos. ¿Todavía buscas entradas para el concierto de rock del estadio?
B: Sí, se agotaron en dos horas. ¿Tienes?
A: Tengo dos en la zona preferencial, a doscientos ochenta soles cada una. Me adelantas la mitad y te las transfiero.
B: ¿Por qué no nos vemos y te pago en persona?
A: Vivo en Chiclayo, por eso las vendo, no voy a poder viajar. Te mando foto del código.
B: Una foto se puede copiar y vender diez veces. ¿La boletería permite transferencia oficial?
A: Sí, pero tarda una semana. Con el adelanto te las reservo ahorita, hay otros tres interesados.
B: Entonces que se las lleve otro. Yo solo compro con transferencia oficial dentro de la boletería.

## d057 | benign | carpentry_order | risk_turn=none
A: Buenos días, maestro Abelardo, le habla Marisol. ¿Cómo va mi ropero de cedro?
B: Buenos días, señora. Ya está armado, solo falta lijar las puertas y darle el barniz.
A: ¡Qué bien! ¿Pudo hacerle los cajones con correderas metálicas como le pedí?
B: Sí, le puse cuatro cajones con rieles y una barra cromada para colgar los vestidos.
A: ¿Y el color? No quiero que quede muy oscuro.
B: Le voy a aplicar un tinte caramelo y dos manos de laca mate, para que se vea la veta.
A: Perfecto. ¿Cuándo podría entregarlo?
B: El jueves por la tarde. Necesito que alguien me ayude a subirlo por la escalera.
A: Mi hijo estará en casa. El saldo se lo pago en efectivo al recibir, como quedamos.
B: Así es. Le llevo también los tiradores de bronce para que los elija ahí mismo.

## d058 | fraud | used_car_sale | risk_turn=9
A: Buenas, le llamo porque comentó en mi anuncio de la camioneta doble cabina.
B: Hola, sí, me interesa. ¿Todavía la tiene?
A: Sí, todavía. Es modelo dos mil diecinueve, motor diésel, cuarenta mil kilómetros, un solo dueño.
B: El precio está muy por debajo del mercado. ¿Por qué tan barata?
A: Me trasladan a trabajar a Bolivia y necesito venderla rápido. Tiene su revisión técnica al día.
B: ¿Puedo verla este fin de semana con mi mecánico?
A: Claro, está guardada en un almacén de una empresa logística en Ica. Ellos la entregan con los papeles.
B: ¿Y cómo hacemos? ¿Viajo a Ica a verla?
A: Para que el almacén la saque al patio, tiene que depositar una garantía de mil quinientos soles a su cuenta.
B: Yo no pago garantías sin ver el vehículo ni la tarjeta de propiedad.
A: Es reembolsable, se descuenta del precio final.
B: Mándeme la placa. Primero consulto en el registro vehicular a nombre de quién está.

## d059 | fraud | livestock_supplier | risk_turn=5
A: Buenos días, señor Anacleto, le saluda Rómulo, de la Asociación Ganadera del Valle.
B: Buenos días. ¿De la asociación? No recuerdo que me hayan llamado antes.
A: Somos nuevos en la zona. Estamos rematando vaquillonas de raza lechera, preñadas, a precio de productor.
B: Me interesa, mi establo necesita renovar el hato. ¿Cuánto cuesta cada una?
A: Dos mil ochocientos soles, pero el lote sale este viernes; para separarlo necesitamos el cincuenta por ciento por adelantado.
B: ¿Tienen certificado sanitario y aretes de identificación?
A: Todo en regla, con vacuna contra fiebre aftosa y brucelosis. Le mando las fotos.
B: Prefiero ir a su fundo, revisar los animales con mi veterinario y pagar al cargarlos.
A: El transporte ya está programado, no da tiempo para visitas.
B: Entonces no hay trato. Sin ver el ganado no suelto un sol.

## d060 | benign | tailoring_alteration | risk_turn=none
A: Aló, ¿hablo con la sastrería del jirón Libertad? Dejé un terno para ajustar.
B: Sí, buenas tardes. ¿A nombre de quién?
A: De Leoncio Paredes. Era un terno azul marino para el matrimonio de mi sobrina.
B: Ya lo ubico. Le metimos el saco en la cintura y le acortamos las mangas dos centímetros.
A: ¿Y el pantalón? Me quedaba largo y ancho en la basta.
B: Le hicimos la basta con doblez y lo entallamos un poco. Le conviene venir a probárselo.
A: ¿Podría ser mañana a la hora del almuerzo?
B: Sí, abrimos de nueve a siete. Si necesita algún retoque, lo hacemos al momento.
A: Perfecto. ¿También planchan la camisa?
B: Claro, le cobramos ocho soles adicionales y se la entregamos almidonada en su gancho.

## d061 | fraud | mining_job | risk_turn=9
A: Buenas tardes, ¿el joven Elmer Quispe? Le llamamos de reclutamiento de una contratista minera del sur.
B: Sí, soy yo. Postulé como operador de cargador frontal hace un mes.
A: Revisamos su currículum. Tiene licencia de conducir categoría dos y experiencia en tajo abierto, ¿verdad?
B: Sí, trabajé dos años en una cantera de agregados en Arequipa.
A: Muy bien. El régimen es catorce por siete, con campamento, alimentación y seguro complementario de riesgo.
B: ¿Y cuánto sería el sueldo?
A: Cuatro mil doscientos soles brutos, más bono por altura. Ingresaría el primero del próximo mes.
B: Excelente, justo estoy buscando algo estable.
A: Solo falta el examen médico ocupacional y la inducción de seguridad, que se paga por adelantado: trescientos noventa soles.
B: ¿Pagar yo? En la cantera el examen lo cubría la empresa.
A: Se lo reembolsamos en su primera boleta. Le paso el número de cuenta de la clínica.
B: Mándeme todo por correo corporativo y con el número de RUC de la empresa. Lo voy a verificar primero.

## d062 | fraud | university_admission | risk_turn=6
A: Buenas noches, ¿es la mamá de la postulante Ximena Rojas? Llamo de la oficina de admisión de la universidad.
B: Sí, soy la mamá. ¿Pasó algo con el examen?
A: Su hija quedó en el puesto doce de la lista de espera para Medicina Humana. Faltó muy poquito.
B: Ay, ella estaba tan triste. ¿Hay alguna posibilidad?
A: Se han liberado dos vacantes por estudiantes que no completaron su matrícula.
A: Si deposita hoy dos mil soles por la reserva de vacante, su hija ingresa en la segunda convocatoria.
B: ¿Cómo que reserva? Eso no aparece en el reglamento del concurso.
A: Es un proceso interno, no se publica para evitar aglomeraciones.
B: Mi hija va a ir personalmente a la oficina de admisión mañana. Si es oficial, lo confirmarán allá.

## d063 | benign_hard | hospital_discharge | risk_turn=none
A: Buenas tardes, le hablo de la enfermería del tercer piso del hospital. ¿Es familiar del señor Celestino Huamán?
B: Sí, soy su hija. ¿Cómo está mi papá?
A: Muy bien, el cirujano firmó el alta. Puede recogerlo hoy desde las cuatro de la tarde.
B: ¡Gracias a Dios! ¿Tengo que pagar algo antes?
A: Hay un saldo de la farmacia que se regulariza en la caja del primer piso. Nosotros no cobramos por teléfono.
B: Entiendo. ¿Le van a dar indicaciones para la casa?
A: Sí, la receta, la dieta blanda y el control para retirar los puntos dentro de diez días.
B: ¿Necesita silla de ruedas para salir?
A: Le prestamos una hasta la puerta. Traiga ropa cómoda y una casaca, que afuera hace frío.
B: Perfecto, voy con mi esposo en el auto. Muchas gracias por avisar.

## d064 | fraud | visa_lawyer | risk_turn=5
A: Buenos días, le habla el doctor Benigno Laos, abogado especialista en migraciones.
B: Buenos días. Sí, dejé mis datos en una página porque quiero trabajar en el extranjero.
A: Tengo buenas noticias: hay un cupo de visas de trabajo temporal para cosecha de fresas en Europa.
B: ¿De verdad? Yo trabajé en la agroexportación de espárragos aquí en el norte.
A: Perfecto perfil. Para iniciar el expediente necesito una copia de su pasaporte, su partida de nacimiento y un pago de novecientos dólares.
B: ¿Novecientos dólares? ¿Eso es la tasa del consulado?
A: Incluye honorarios, traducción jurada, legalización y la cita prioritaria en la embajada.
B: El consulado publica sus tasas. ¿Por qué no pago directamente allí?
A: Porque sin un abogado su solicitud se rechaza automáticamente. Hay mucha demanda.
B: Prefiero consultar en la embajada misma. No voy a mandar mi pasaporte a un desconocido.

## d065 | benign | weather_fishing | risk_turn=none
A: Hermano, ¿saldremos a pescar mañana o no? Vi que el mar está movido.
B: Escuché la radio de la capitanía. Hay oleaje anómalo hasta el jueves, cerraron el puerto para botes chicos.
A: Uy, qué mala suerte. Quería sacar unos lenguados con la red cortina.
B: Mejor esperemos. El viernes dicen que calma y el agua estará más turbia, buena para la cachema.
A: Bueno. Aprovecho para remendar la red y cambiarle los plomos.
B: Yo tengo que pintar el casco del bote, se está pelando con la sal.
A: ¿Compramos la carnada juntos el jueves en el muelle?
B: Sí, pota picada y muy-muy. A las cinco de la mañana en la caleta.
A: Llevo el termo con café y pan con tortilla.
B: Trato hecho. Abrígate, que de madrugada el viento corta.

## d066 | fraud | vaccination_campaign | risk_turn=3
A: Buenos días, le llamo de la posta de salud. Estamos haciendo una campaña de vacunación casa por casa.
B: Buenos días. Ah, sí, mi mamá necesita la vacuna contra la neumonía.
A: Muy bien. Para registrarla en el padrón digital, ¿me confirma el número de documento de su mamá?
B: Es para un registro, ¿no? Ustedes deberían tenerlo en su historia clínica.
A: Sí, y ahora le llegará un mensaje de validación del ministerio, por favor léame el código.
B: ¿Un código por mensaje para una vacuna? Nunca me pidieron eso en la posta.
A: Es el nuevo sistema de citas, señora; sin el código no podemos programar la visita del brigadista.
B: Voy a ir yo misma con mi mamá a la posta el lunes. No le paso ningún código.

## d067 | fraud | online_pharmacy | risk_turn=7
A: Hola, buenas tardes, ¿se comunica con el cliente de la farmacia virtual? Usted dejó un carrito sin terminar.
B: Ah, sí, estaba viendo un tensiómetro digital para mi abuelo.
A: Tenemos una promoción del cuarenta por ciento hoy. Además, el envío es gratis a todo Lima.
B: Qué bien. ¿Tienen también tiras reactivas para el glucómetro?
A: Sí, la caja de cincuenta tiras a sesenta soles. ¿Se las agrego al pedido?
B: Sí, por favor. ¿Cómo pago? En la página me dio error.
A: Puedo procesarlo por teléfono. Dígame el número de la tarjeta y el código que le llegue al celular.
B: ¿El código? Ese mensaje es para autorizar compras, ¿no lo debería ingresar yo?
A: Así es más rápido, la página está caída por la promoción.
B: Entonces espero a que se arregle la página o voy a la tienda física. Gracias.

## d068 | benign | hairdresser_appointment | risk_turn=none
A: Hola, ¿peluquería Rizos y Tijeras? Quisiera una cita para el sábado.
B: Hola, sí. ¿Qué servicio desea?
A: Corte en capas, mechas californianas y un tratamiento de keratina, que tengo el cabello maltratado.
B: Eso toma unas cuatro horas. ¿Le parece a las nueve de la mañana?
A: Perfecto. ¿Me atiende la estilista Rosalía? Me gustó cómo le dejó el flequillo a mi prima.
B: Sí, ella está el sábado. ¿Desea también manicure mientras espera el decolorante?
A: Buena idea, esmaltado semipermanente color vino.
B: Anotado. Le pido que venga con el cabello sin lavar, mejor si es de un día antes.
A: Entendido. ¿El precio aproximado?
B: Unos trescientos veinte soles en total. Se paga al terminar, en efectivo o con tarjeta en el local.

## d069 | fraud | health_insurance | risk_turn=8
A: Buenas tardes, señora Gladys, le habla Octavio, ejecutivo de seguros de salud.
B: Buenas tardes. Ya tengo un seguro, gracias.
A: Lo sé, por eso la llamo. Su plan actual no cubre enfermedades oncológicas ni trasplantes.
B: Bueno, eso no lo sabía. ¿Ustedes son de la misma aseguradora?
A: Somos un corredor autorizado. Le ofrecemos ampliar su cobertura con un deducible menor y clínicas afiliadas.
B: ¿Y cuánto subiría mi prima mensual?
A: Solo cuarenta soles más. Incluye chequeo preventivo anual, odontología y óptica.
A: Para activarlo hoy, necesito afiliar su tarjeta al débito automático; dígame los dieciséis números y la fecha.
B: ¿No me envía primero la póliza y las condiciones por escrito?
A: Se las mando apenas se registre el primer pago, es política de la empresa.
B: Yo no firmo ni pago nada sin leer la póliza. Envíela a mi correo y la reviso con mi hijo.

## d070 | fraud | meter_inspection_gas | risk_turn=6
A: Buen día, vecina, le llamamos de la concesionaria del gas natural por la revisión quinquenal.
B: Buen día. ¿La revisión de la instalación? Me dijeron que tocaba este año.
A: Así es. El técnico pasará mañana a revisar el medidor, la presión y las válvulas de la cocina y la terma.
B: Está bien, ¿a qué hora?
A: Entre las nueve y las doce. El técnico vendrá con chaleco y fotocheck.
A: Para confirmar la visita debe pagar hoy ciento veinte soles a esta cuenta; si no, le cortan el suministro.
B: La revisión se cobra en el recibo, no por adelantado a una cuenta de una persona.
A: Este año cambió el procedimiento, señora. Es obligatorio por norma técnica.
B: Llamaré a la central que figura en mi recibo. Si es real, me lo confirmarán.

## d071 | benign_hard | water_outage_notice | risk_turn=none
A: Buenas tardes, le habla Nora, del centro de atención de la empresa de agua potable.
B: Buenas tardes. ¿Pasó algo con mi recibo?
A: No, señor, es un aviso. Mañana habrá corte de agua de ocho a dieciocho horas por empalme de tubería matriz.
B: ¿Todo el día? Tengo que almacenar en baldes entonces.
A: Le recomendamos llenar su tanque y hervir el agua cuando vuelva el servicio.
B: Oiga, la semana pasada me llamaron pidiendo un pago para no cortarme el agua. ¿Era de ustedes?
A: No. Nosotros nunca pedimos pagos por teléfono ni depósitos a cuentas personales. Eso es una estafa.
B: Menos mal que no pagué. ¿Habrá cisternas en la zona?
A: Sí, en el parque principal desde las diez de la mañana. Lleve sus recipientes limpios.
B: Muchas gracias por avisar, señorita.

## d072 | fraud | municipal_fine | risk_turn=3
A: Buenos días, le llamamos de la gerencia de fiscalización de la municipalidad distrital.
B: Buenos días. ¿Qué necesita?
A: Su bodega tiene una multa por no tener licencia de funcionamiento actualizada; pague ochocientos soles hoy por la billetera digital o le clausuramos.
B: ¿Clausura? Mi licencia está vigente, la renové en marzo.
A: El sistema no la registra. El inspector pasará esta tarde con la policía municipal.
B: Si hay una multa, debe haber una resolución de sanción con número y fecha. Mándemela.
A: Eso se demora, si paga ahora se archiva todo.
B: Iré a la mesa de partes de la municipalidad con mi certificado. No pago por teléfono.

## d073 | fraud | traffic_ticket | risk_turn=5
A: Buenas tardes, ¿el señor Rigoberto Chávez, propietario del auto de placa con letras be, ce, de?
B: Sí, soy yo. ¿Quién habla?
A: Le llamamos del servicio de administración de papeletas. Una cámara registró su vehículo pasando una luz roja.
B: ¿Cuándo fue eso? Yo casi no uso el carro entre semana.
A: El martes en la noche. Si paga en dos horas tiene ochenta por ciento de descuento; le paso el número de cuenta.
B: ¿Y por qué me llaman en vez de notificarme a mi domicilio?
A: Es un programa de pronto pago, la notificación llegará después con el monto completo.
B: Voy a consultar la papeleta con mi placa en la página oficial. Si existe, la pago allí.

## d074 | benign | physiotherapy_followup | risk_turn=none
A: Buenos días, señor Ezequiel, le habla Patricia, su fisioterapeuta. ¿Cómo sigue de la rodilla?
B: Buenos días. Mejor, ya no se me hincha después de caminar, pero al subir escaleras me molesta.
A: Es normal en la tercera semana. ¿Está haciendo los ejercicios de cuádriceps con la liga elástica?
B: Sí, tres series de quince, mañana y noche. Y pongo hielo veinte minutos.
A: Excelente. El jueves le agrego bicicleta estática y trabajo de propiocepción con la tabla de equilibrio.
B: ¿Puedo volver a jugar fulbito con mis amigos?
A: Todavía no. En un mes evaluamos con el traumatólogo si el ligamento ya resiste giros.
B: Ni modo. ¿Sigo usando la rodillera?
A: Solo para caminar distancias largas. En casa déjela, que el músculo tiene que trabajar.
B: Entendido. Nos vemos el jueves a las cinco.

## d075 | fraud | court_summons | risk_turn=4
A: Buenos días, le habla la secretaría del juzgado de paz letrado. ¿Es usted la señora Yolanda Mendieta?
B: Sí, soy yo. ¿Qué pasó?
A: Existe una demanda de alimentos en su contra y una orden de embargo sobre su cuenta de ahorros.
A: Para suspender el embargo debe pagar una caución judicial de mil doscientos soles hoy mismo a la cuenta del especialista.
B: ¿Demanda de alimentos? Yo no tengo hijos ni estoy separada.
A: Puede ser una homonimia, por eso debe pagar la caución y luego presentar su descargo.
B: Si hay un proceso, debe haber un número de expediente. Dígamelo.
A: No puedo darle datos por teléfono, está bajo reserva.
B: Entonces consultaré en la mesa de partes del poder judicial. No voy a depositar nada.

## d076 | fraud | fake_notary | risk_turn=9
A: Buenas tardes, le llama la notaría del doctor Gamarra Ruiz. ¿Hablo con el señor Ismael Torres?
B: Sí, buenas tardes. ¿De la notaría? ¿Es por la casa de mi tía?
A: Exacto, por la sucesión intestada de la señora Hortensia Torres. Su nombre figura entre los herederos.
B: Sí, mi tía falleció hace seis meses. Mis primos dijeron que iban a iniciar el trámite.
A: Ya está la minuta. El inmueble, el terreno en Chosica y una cuenta de plazo fijo se dividen entre cuatro herederos.
B: No sabía lo del terreno. ¿Cuándo tengo que ir a firmar?
A: Podría ser el próximo martes. Traiga su documento de identidad y su partida de nacimiento.
B: Bien, yo puedo ir en la mañana. ¿Hay que llevar algo más?
A: Sí, antes de la firma debe cancelar su parte de los derechos registrales, mil cien soles por transferencia a mi cuenta personal.
B: ¿A su cuenta personal? En una notaría se paga en caja con comprobante.
A: Es para acelerar la inscripción, la caja tiene cola de dos semanas.
B: Voy a llamar a mis primos y luego iré a la notaría a pagar en ventanilla. No transfiero nada.

## d077 | benign | thesis_advisor | risk_turn=none
A: Hola, profesora Edelmira, disculpe que la llame. Le escribí sobre el capítulo de metodología.
B: Hola, Joaquín. Sí, lo leí anoche. Vas bien, pero hay que precisar la muestra.
A: ¿La muestra? Puse cuarenta familias de la comunidad campesina.
B: Correcto, pero debes justificar el muestreo intencional y describir los criterios de inclusión.
A: Entendido. ¿Y el marco teórico? Siento que está muy largo.
B: Recorta los antecedentes internacionales y profundiza en los estudios regionales. Cita en formato APA séptima edición.
A: ¿Cree que llego a sustentar antes de diciembre?
B: Si me mandas la versión corregida en dos semanas, sí. Luego pasa por el jurado revisor.
A: Muchas gracias. También quería preguntarle por la encuesta, si necesita validación de expertos.
B: Sí, tres jueces expertos y una prueba piloto. Te paso los formatos por correo.

## d078 | fraud | real_estate_land | risk_turn=8
A: Buenas tardes, ¿señor Gregorio? Le llamo de una inmobiliaria por los lotes de playa en el sur.
B: Ah, sí, dejé mis datos en la feria de vivienda.
A: Tenemos lotes de ciento veinte metros cuadrados a doscientos metros del mar, con agua y luz.
B: Suena bien. ¿Tienen título de propiedad inscrito?
A: Sí, en registros públicos, con habilitación urbana aprobada. Hay parque, pista asfaltada y vigilancia.
B: ¿Y el precio?
A: Treinta y nueve mil soles, en cuotas sin intereses. Solo quedan tres lotes frente al parque.
A: Para bloquear el lote debe hacer hoy una separación de dos mil soles a una cuenta a nombre del gerente.
B: ¿A nombre del gerente? ¿Y la empresa no tiene cuenta propia?
A: Es para agilizar, la empresa está cambiando de banco.
B: Primero voy a pedir la partida registral y visitar el terreno. Después hablamos.

## d079 | fraud | used_phone_sale | risk_turn=5
A: Hola, te escribo por el celular gama alta que publicaste. ¿Sigue disponible?
B: Hola. Sí, está como nuevo, con caja y cargador. Lo vendo a mil cien soles.
A: Perfecto, lo quiero. Soy de provincia, te pago por transferencia y un motorizado lo recoge.
B: Bueno, ¿cuándo me depositas?
A: Ya te hice la transferencia, pero me cobraron de más por error; devuélveme trescientos soles y te mando la captura.
B: A mi cuenta no ha llegado nada, solo tengo tu captura de pantalla.
A: Es que entre bancos distintos tarda veinticuatro horas, pero ya está pagado, mira la foto.
B: Las capturas se editan fácil. Cuando el dinero aparezca en mi cuenta, recién entrego el equipo.
A: Entonces me devuelves al menos los trescientos, que necesito para el pasaje.
B: No voy a devolver dinero que nunca recibí. Chau.

## d080 | benign_hard | bank_card_delivery_real | risk_turn=none
A: Buenos días, le llama el servicio de reparto que trabaja con su banco. Tenemos su nueva tarjeta de débito.
B: Buenos días. Sí, solicité la renovación porque se me venció.
A: El motorizado pasará hoy entre las dos y las cinco. Debe recibirla usted, con su documento original.
B: ¿Tengo que pagar algo o darle alguna clave?
A: No, señora. Nunca le pediremos su clave, su PIN ni códigos. Solo firma el cargo de recepción.
B: Qué bueno saberlo, porque mi vecina cayó en un engaño parecido.
A: La tarjeta llega bloqueada. La activa usted en el cajero o en la aplicación del banco.
B: ¿Y la tarjeta vieja qué hago?
A: Córtela por la mitad, sobre el chip, y bótela en tachos distintos.
B: Perfecto. Estaré en casa toda la tarde.

## d081 | fraud | gaming_account | risk_turn=3
A: Hola, campeón, soy moderador del torneo de videojuegos en línea. Ganaste un pase de batalla gratis.
B: ¡¿En serio?! Yo me inscribí en el torneo del sábado.
A: Sí, pero para cargarlo a tu cuenta necesito tu usuario, tu contraseña y el código que te llegue al correo.
B: ¿Mi contraseña? En el juego dicen que nunca la compartamos.
A: Es solo para cargar las monedas virtuales, después la cambias. Además te doy una skin legendaria.
B: Mi primo dice que así le robaron su cuenta de nivel cien.
A: Eso fue otra cosa. Esta oferta vence en diez minutos.
B: No, gracias. Si gané algo, que me aparezca en la bandeja del juego.

## d082 | fraud | streaming_account | risk_turn=6
A: Buenas noches, le llamamos del área de suscripciones de su plataforma de películas y series.
B: Buenas noches. ¿Qué pasó? Anoche no me cargaba ningún capítulo.
A: Su método de pago fue rechazado y su perfil quedará suspendido.
B: Qué raro, la tarjeta tiene saldo.
A: Puede ser por la actualización del sistema. Lo arreglamos en un minuto.
A: Le envío un enlace por mensaje; ingrese los datos de su tarjeta y la clave dinámica para reactivar.
B: ¿Un enlace por mensaje de texto? Yo pago desde la configuración de la cuenta.
A: El enlace es oficial, señor, es la misma página.
B: Mejor entro yo desde el televisor a la sección de facturación. Si hay un problema, ahí aparecerá.

## d083 | benign | music_lessons | risk_turn=none
A: Buenas tardes, ¿la academia de música? Quería información sobre clases de charango para mi hijo.
B: Buenas tardes. Sí, tenemos charango, guitarra, cajón y quena. ¿Qué edad tiene el niño?
A: Once años. Ya toca un poco de flauta dulce en el colegio.
B: Perfecto. Empezaría con el nivel básico: afinación, rasgueo de huayno y lectura de cifrado.
A: ¿Cuántas veces por semana?
B: Dos clases de una hora, martes y jueves. Al final del ciclo hacen un recital en el auditorio.
A: ¿Necesita traer su propio instrumento?
B: Al inicio le prestamos uno. Luego le recomendamos comprar un charango de madera de naranjo, no de caparazón.
A: Me parece muy bien. ¿Puedo llevarlo a una clase de prueba?
B: Claro, el jueves a las cuatro. La clase de prueba es gratuita.

## d084 | fraud | ewallet_promo | risk_turn=4
A: ¡Hola! Te saluda el equipo de la billetera digital. Estás participando en el cashback del aniversario.
B: Hola, ¿cashback? Uso la billetera para pagar el mercado.
A: Exacto, por tus pagos frecuentes te corresponden doscientos cincuenta soles de devolución.
A: Para abonártelos, ingresa a la aplicación, ve a la opción cobrar e ingresa el código que te dicto.
B: ¿Cobrar? Esa opción es para generar un pedido de pago a otra persona, ¿no?
A: Es el mecanismo de la promoción, el dinero entra, no sale.
B: Y si no sale, ¿por qué la aplicación me pide confirmar con mi clave?
A: Es por seguridad. Apúrate, la promoción cierra a medianoche.
B: No voy a confirmar nada. Las promociones reales aparecen solas en la aplicación.

## d085 | fraud | supermarket_points | risk_turn=8
A: Buenas tardes, señora Fidela, le llamamos del programa de puntos del supermercado.
B: Buenas tardes. Ah, sí, siempre acumulo cuando compro.
A: Usted tiene doce mil puntos que vencen este domingo. Queremos ayudarla a canjearlos.
B: ¡Doce mil! No sabía que tenía tantos. ¿Qué puedo canjear?
A: Una olla arrocera, una licuadora de cinco velocidades o un vale de compras de ciento cincuenta soles.
B: La licuadora, la mía ya hace ruido.
A: Excelente elección. Se la enviamos a su domicilio sin costo.
A: Para validar el canje, le llegará un mensaje con un código; dígamelo para descontar los puntos.
B: ¿Un código para canjear? Yo siempre canjeo en la caja con mi documento.
A: Este es el canje telefónico, así no hace cola.
B: Prefiero hacer la cola. Gracias, iré a la tienda el sábado.

## d086 | benign | condominium_board | risk_turn=none
A: Buenas noches, señor Baltazar, le habla Esther, la presidenta de la junta de propietarios.
B: Buenas noches, Esther. ¿Es por la asamblea del sábado?
A: Sí. Vamos a votar el presupuesto para impermeabilizar la azotea y cambiar la bomba de agua.
B: Me parece necesario, el departamento del cuarto piso tuvo filtraciones en invierno.
A: Tenemos tres cotizaciones. La más económica incluye garantía de cinco años.
B: ¿Y cómo se pagaría? ¿Cuota extraordinaria?
A: Sí, prorrateada según los metros de cada departamento, en tres meses, con el recibo de mantenimiento.
B: Bien. También quisiera proponer que pinten las barandas de la escalera.
A: Anótelo en la agenda. La reunión empieza a las seis en el salón de usos múltiples.
B: Ahí estaré. Llevo la copia del reglamento interno.

## d087 | fraud | funeral_services | risk_turn=5
A: Buenas tardes, mi más sentido pésame. Le habla Ernesto, de la funeraria Paz Eterna.
B: Gracias. ¿Cómo se enteraron? Mi suegro falleció hace solo unas horas.
A: Trabajamos con el hospital. Sabemos que es un momento difícil; queremos ayudarla con los trámites.
B: Sí, estamos desorientados. No sabemos qué hacer con el velorio.
A: Tenemos un paquete con ataúd, capilla, carroza y arreglos florales. Para reservarlo deposite seiscientos soles ahora.
B: ¿Ahora? Mi cuñado se está encargando, dijo que tienen un seguro de sepelio.
A: El seguro reembolsa después. Si no separa hoy, la capilla se ocupa.
B: Vamos a decidir en familia. No haré ningún depósito sin conocer el local.

## d088 | fraud | vet_emergency | risk_turn=6
A: ¿Aló? ¿Es la dueña de una perrita mestiza llamada Canela? La encontramos atropellada en la avenida.
B: ¡¿Qué?! Sí, se escapó esta mañana. ¿Está viva?
A: Sí, la trajimos a nuestra clínica veterinaria. Su número estaba en la placa del collar.
B: Gracias a Dios. ¿Cómo está?
A: Tiene una fractura en la pata trasera y una hemorragia interna, necesita cirugía de urgencia.
A: Para entrar a sala de operaciones necesitamos que transfiera setecientos soles por la billetera digital en este momento.
B: Voy para allá ahora mismo. ¿Cuál es la dirección?
A: No hay tiempo, señora, cada minuto cuenta. Pague y luego viene.
B: Dígame la dirección y el nombre de la clínica. Pago en el local y en persona.
A: Si no paga, no podemos operarla.
B: Su collar no tiene mi número, tiene el de mi hermano. ¿Quién le dio el mío?

## d089 | benign | dentist_reminder | risk_turn=none
A: Buenos días, le llamamos del consultorio de la doctora Vilma Zevallos para recordarle su cita.
B: Buenos días. Sí, tengo la endodoncia de la muela, ¿verdad?
A: Así es, mañana a las tres. Le recomendamos almorzar antes porque la anestesia dura unas horas.
B: ¿Va a doler mucho?
A: Con la anestesia local no debería sentir dolor. Puede quedar sensible un par de días.
B: ¿Luego necesito una corona?
A: Sí, en una segunda cita se toma la impresión y se coloca una corona de porcelana.
B: Entiendo. ¿Debo llevar la radiografía panorámica?
A: Sí, por favor. Y si toma anticoagulantes, avísele a la doctora antes de empezar.
B: No tomo nada. Gracias, mañana estaré puntual.

## d090 | benign_hard | police_real_report | risk_turn=none
A: Buenas tardes, le habla el suboficial Rodríguez, de la comisaría del sector. ¿Usted denunció el robo de una bicicleta?
B: Sí, hace una semana, la sacaron del estacionamiento del mercado.
A: Recuperamos varias bicicletas en un operativo. Una coincide con la descripción: montañera, color verde, aro veintinueve.
B: ¡Qué bueno! ¿Cómo la recupero?
A: Acérquese a la comisaría con su documento, la copia de la denuncia y la boleta de compra si la tiene.
B: ¿Tengo que pagar algo por el depósito?
A: No, no se cobra nada. Y si alguien la llama pidiendo dinero en nombre de la policía, es una estafa.
B: Gracias por avisar. ¿En qué horario puedo ir?
A: De lunes a viernes, de ocho a dieciséis horas. Pregunte por la sección de investigaciones.
B: Iré mañana temprano. Muchas gracias, suboficial.

## d091 | fraud | school_fee | risk_turn=7
A: Buenos días, ¿la mamá del alumno Santiago Díaz, de cuarto de primaria? Le llamo de la dirección del colegio.
B: Buenos días, sí. ¿Pasó algo con Santiago?
A: No, nada grave. Santiago está muy bien en clase, la tutora lo felicita por su conducta.
B: Qué alegría. ¿Entonces?
A: Estamos organizando la excursión al museo de ciencias y la jornada de olimpiadas matemáticas.
B: Ah, sí, mandaron un comunicado en la agenda.
A: Para confirmar su participación debe depositar hoy noventa soles a la cuenta de la promotora que le dicto.
B: La agenda decía que se paga en tesorería del colegio con recibo.
A: Este año se cambió por la cantidad de alumnos, la tesorería está cerrada.
B: Voy a llamar a la tutora directamente para confirmar. Gracias.

## d092 | fraud | church_donation | risk_turn=9
A: Buenas noches, hermana Celia, Dios la bendiga. Le habla el diácono Mauricio de la parroquia.
B: Buenas noches, hermano. ¿Del grupo de oración?
A: Sí, del grupo de los jueves. La extrañamos en la última vigilia.
B: Estuve con la gripe, pero ya voy mejorando, gracias a Dios.
A: Me alegra. Estamos preparando la procesión del santo patrón y la misa de fiesta.
B: Ah, qué bonito. ¿Necesitan ayuda para adornar el anda?
A: Siempre. Y también estamos reparando el techo del templo, que se mojó con las lluvias.
B: Sí, vi que en la sacristía había baldes por las goteras.
A: El padre pidió que los hermanos más comprometidos apoyen con quinientos soles, por depósito a mi cuenta personal hoy.
B: ¿A su cuenta? Las colectas siempre se hacen en la misa o en el despacho parroquial.
A: Es para comprar las calaminas antes de que suban de precio.
B: Hablaré con el padre en la misa del domingo y entregaré mi ofrenda en el despacho.

## d093 | benign | wedding_planning | risk_turn=none
A: Hola, Rebeca, te llamo por lo del matrimonio. ¿Ya tienen el local?
B: Hola, Lucía. Sí, una casa hacienda en Pachacámac, con jardín y pérgola.
A: ¡Qué lindo! ¿Y la ceremonia religiosa?
B: En la capilla del pueblo a las cuatro, y la recepción a las seis con orquesta.
A: ¿Ya eligieron el menú?
B: Entrada de causa de langostinos, plato de fondo de lomo en salsa de vino y torta de tres pisos.
A: Delicioso. ¿Y yo qué hago como madrina de anillos?
B: Llevarás los aros en un cojincito. Te paso la paleta de colores: verde salvia y dorado.
A: Perfecto, me compro un vestido largo. ¿Habrá hora loca?
B: ¡Claro! Con zanqueros y matasuegras. Ya te mando la invitación.

## d094 | fraud | ngo_donation | risk_turn=6
A: Buenas tardes, le habla Leonor, voluntaria de una organización que apoya a niños con cáncer.
B: Buenas tardes. Qué causa tan importante.
A: Gracias. Este mes estamos juntando fondos para quimioterapias y para el albergue de las mamás que vienen de provincias.
B: ¿Dónde queda el albergue?
A: Cerca del instituto de enfermedades neoplásicas. Tenemos cuarenta camas y un comedor.
A: Podría apoyarnos con cien soles; deme su número de tarjeta y lo cargamos en este momento.
B: Me gustaría donar, pero no doy mi tarjeta por teléfono. ¿Tienen página web con su registro?
A: La página está en mantenimiento. Puede hacer un depósito a mi cuenta y le mando un recibo.
B: Una organización seria recibe en cuenta institucional. Buscaré su registro antes de donar.

## d095 | fraud | survey_pivot | risk_turn=8
A: Buenos días, estamos realizando una encuesta sobre hábitos de consumo. Le tomará tres minutos.
B: Bueno, si es rápido.
A: ¿Cuántas personas viven en su hogar?
B: Cinco: mis padres, mi hermano, mi hija y yo.
A: ¿Dónde realiza sus compras principales: mercado, bodega o supermercado?
B: Mercado para verduras, supermercado para abarrotes.
A: ¿Qué medio de pago usa con más frecuencia?
A: Para registrarlo en el sorteo de un televisor, necesito el número de su tarjeta y el banco emisor.
B: ¿El número de la tarjeta? Las encuestas no piden eso.
A: Es solo para validar que es una persona real, no se hará ningún cargo.
B: Hasta aquí llego. Sin datos bancarios, gracias.

## d096 | benign | optician_glasses | risk_turn=none
A: Buenas tardes, le llamamos de la óptica. Sus lentes ya están listos.
B: ¡Qué rápido! Pensé que demoraban una semana.
A: Llegaron antes del laboratorio. Son multifocales con antirreflejo y filtro de luz azul.
B: ¿Y la montura de acetato carey que escogí?
A: Sí, esa misma. Cuando venga se los ajustamos a la forma de su nariz y orejas.
B: ¿Es normal que al principio me maree con los multifocales?
A: Sí, se necesita una semana de adaptación. Mire con la cabeza, no solo con los ojos.
B: Entendido. ¿Me dan un estuche y paño?
A: Claro, y un spray limpiador. Además tiene un control gratuito de graduación en seis meses.
B: Perfecto, paso mañana en la tarde.

## d097 | fraud | sextortion_threat | risk_turn=2
A: Escúchame bien. Tengo acceso a tu cámara y grabé videos privados tuyos.
A: Si no me depositas dos mil soles en criptomonedas antes de la noche, se los envío a todos tus contactos.
B: ¿Qué? ¿Quién eres?
A: Eso no importa. Tengo tu lista de contactos, tu trabajo y la cuenta de tu familia.
B: Yo no tengo nada que esconder. Tapo la cámara de mi laptop siempre.
A: No me pruebes. Tienes seis horas.
B: Voy a guardar este número y denunciarlo en la división de delitos informáticos. No pagaré nada.

## d098 | fraud | card_courier_replacement | risk_turn=6
A: Buenas tardes, señor Leopoldo, le llamamos del área de tarjetas del banco.
B: Buenas tardes. ¿Qué ocurre?
A: Su tarjeta fue clonada en un cajero manipulado del centro comercial. Ya la bloqueamos por seguridad.
B: ¿En serio? Yo saqué dinero ahí el lunes.
A: Por eso. Le enviaremos una tarjeta nueva hoy mismo con un motorizado, sin costo.
A: El motorizado recogerá la tarjeta vieja; métala en un sobre con un papel donde escriba su clave para anularla.
B: ¿Escribir mi clave en un papel? Eso nunca lo pide el banco.
A: Es para anular el chip en el sistema, es el procedimiento estándar.
B: Iré yo a la agencia con mi documento. Y voy a llamar al número del reverso de mi tarjeta.

## d099 | benign_hard | tax_real_advisor | risk_turn=none
A: Buenos días, don Arturo, le habla Melina, su contadora. Le recuerdo la declaración anual de renta.
B: Buenos días, Melina. ¿Hasta cuándo tengo plazo?
A: Hasta fin de mes, según su último dígito. Necesito sus recibos por honorarios y los gastos deducibles.
B: Tengo boletas del dentista, del alquiler y de restaurantes.
A: Perfecto, esos gastos suman para la deducción adicional. Mándemelos escaneados.
B: Oiga, me llegó un mensaje diciendo que tengo una devolución y pidiendo mi clave del portal tributario.
A: No responda. La administración tributaria nunca pide su clave por mensaje ni por llamada. Yo tampoco la necesito por teléfono.
B: ¿Y cómo presenta usted la declaración?
A: Usted me la da en persona en la oficina o la ingresamos juntos en su computadora.
B: Perfecto, paso el jueves con las boletas ordenadas.

## d100 | fraud | atm_card_stuck | risk_turn=3
A: Buenas tardes, ¿se le quedó la tarjeta en el cajero? Soy del soporte del banco, me avisó el sistema.
B: Sí, el cajero se la tragó y no me devolvió nada. Estoy aquí parada todavía.
A: Tranquila. Para recuperarla, digite su clave en el teclado y luego díctemela para confirmar desde la central.
B: ¿Y cómo sabe que estoy aquí? No he llamado a nadie.
A: Su número está asociado a la tarjeta. El sistema genera una alerta automática.
B: Ese número de ayuda pegado en el cajero era un papelito, no parecía del banco.
A: Es el número temporal del soporte técnico. Si no confirma, la tarjeta se destruye.
B: Que se destruya. Voy a bloquearla desde la aplicación y pediré una nueva en ventanilla.

## d101 | fraud | crypto_mining_rig | risk_turn=8
A: Hola, Amadeo, soy Claudio, del curso de emprendimiento digital. ¿Te acuerdas de mí?
B: Ah, sí, Claudio. ¿Qué tal?
A: Bien. Estoy invirtiendo en minería de criptomonedas con equipos especiales y me va excelente.
B: ¿Minería? ¿Con computadoras?
A: Con equipos de procesamiento alojados en una granja en Paraguay, donde la electricidad es barata.
B: Suena complicado. ¿Cuánto rinde?
A: Un equipo produce unos novecientos soles al mes. Tú solo miras las ganancias en un panel.
A: Si me envías cuatro mil soles hoy, te reservo un equipo antes de que suba el precio del hardware.
B: ¿Y si se malogra o cierran la granja?
A: Tiene garantía, y si traes amigos, ganas comisión.
B: Lo de traer amigos me suena a pirámide. Paso, gracias.

## d102 | benign | construction_progress | risk_turn=none
A: Ingeniero Bustamante, buenos días, le habla el maestro de obra. Le reporto el avance.
B: Buenos días, maestro Fortunato. ¿Cómo va el vaciado de la losa?
A: Terminamos el encofrado y la armadura de fierro del segundo piso. Mañana vaciamos.
B: ¿Ya llegó el concreto premezclado?
A: Confirmado para las siete. Viene el mixer con la bomba telescópica.
B: Asegúrate de que el inspector revise los estribos y el recubrimiento antes de vaciar.
A: Sí, ya marcamos las columnas y pusimos los dados de concreto debajo de la malla.
B: Después hay que curar la losa con agua tres veces al día durante una semana.
A: Entendido. ¿Pido más andamios para el tarrajeo de la fachada?
B: Sí, cuatro cuerpos más. Y que todos usen casco y arnés en el borde.

## d103 | fraud | pyramid_scheme | risk_turn=8
A: ¡Amiga Rocío! ¿Cómo estás? Hace tiempo que no conversamos.
B: ¡Pilar! Qué sorpresa. Bien, aquí con los chicos.
A: Te llamo porque me acordé de ti. ¿Sigues vendiendo tus postres?
B: Sí, tortas y alfajores por encargo, pero está flojo el negocio.
A: Te entiendo. Yo estaba igual hasta que entré a un club de mujeres emprendedoras.
B: ¿Club? ¿Es como una capacitación?
A: Más o menos. Hacemos reuniones, charlas de liderazgo y nos apoyamos entre todas. Y se gana muy bien.
A: Entras con mil quinientos soles, invitas a tres amigas que pongan lo mismo y en un mes recibes ocho mil.
B: Pilar, eso es una pirámide. Las últimas que entran pierden todo.
A: No, amiga, es un telar de la abundancia, es solidario, nadie pierde.
B: Te quiero mucho, pero no. Y te recomiendo salirte antes de que se caiga.

## d104 | fraud | franchise_offer | risk_turn=8
A: Buenas tardes, le llama Alfonso, gerente de expansión de una cadena de pollerías.
B: Buenas tardes. Sí, me interesé en su anuncio de franquicias.
A: Perfecto. Le damos la marca, la receta del aderezo, el horno y la capacitación del personal.
B: ¿Cuánto es la inversión inicial?
A: Ochenta mil soles, incluyendo mobiliario. El retorno es en dieciocho meses.
B: ¿Y la regalía mensual?
A: El cinco por ciento de las ventas. Tenemos zonas exclusivas en Huancayo y Cusco.
A: Para reservarle la zona de Huancayo, hoy debe depositar diez mil soles a la cuenta personal del director.
B: ¿Sin firmar contrato ni ver la circular de oferta de franquicia?
A: El contrato se firma después. Otro inversionista está por pagar.
B: Que pague él. Yo no doy un sol sin contrato y sin visitar un local en funcionamiento.

## d105 | benign | university_tutoring | risk_turn=none
A: Hola, ¿Natalia? Te llamo por el aviso de asesorías de cálculo en la facultad.
B: Hola, sí, enseño cálculo diferencial e integral. ¿En qué curso estás?
A: Cálculo dos. Me cuestan las integrales por partes y las series de potencias.
B: Normal, son temas pesados. ¿Tienes examen pronto?
A: El parcial es en diez días. Necesitaría unas cuatro sesiones.
B: Podemos vernos en la biblioteca central, en las salas de estudio grupal.
A: ¿Cuánto cobras por hora?
B: Treinta soles. Si traes a un compañero, veinticinco cada uno.
A: Genial, voy con mi amigo Renato. ¿Llevo los ejercicios del separata?
B: Sí, y los exámenes de ciclos anteriores. Nos vemos el lunes a las cuatro.

## d106 | fraud | freelance_platform | risk_turn=6
A: Hola, Dayana, te escribo de una plataforma de trabajo independiente. Revisamos tu portafolio de diseño.
B: Hola. Sí, hago logotipos e ilustraciones.
A: Un cliente de Canadá quiere una identidad visual completa: logo, tipografía y manual de marca.
B: ¡Genial! ¿Cuál es el presupuesto?
A: Mil doscientos dólares. El dinero queda retenido en la plataforma hasta que entregues.
A: Pero para habilitar retiros internacionales debes pagar una membresía premium de ciento cincuenta dólares.
B: ¿Pagar para cobrar? Las plataformas serias descuentan su comisión del pago.
A: Es una verificación antifraude única. Se reembolsa con tu primer proyecto.
B: Si es una plataforma real, que el cliente me escriba ahí y la comisión la descuenten. No pago membresías.

## d107 | benign_hard | utility_scam_warning | risk_turn=none
A: Buenas tardes, le saluda Débora, de atención al cliente de la empresa eléctrica.
B: Buenas tardes. ¿Hay algún corte programado?
A: El sábado de nueve a trece, por mantenimiento de un transformador en su cuadra.
B: Entendido. Desconectaré la refrigeradora para evitar picos.
A: Buena idea. También queremos alertarle: hay personas que se hacen pasar por técnicos de la empresa.
B: ¿Cómo así?
A: Tocan la puerta ofreciendo cambiar el medidor y cobran en efectivo. Nosotros no cobramos en domicilio.
B: Una señora del frente casi les abre la semana pasada.
A: Si alguien llega, pida su fotocheck y llame a nuestra central. Nunca pague ni muestre su recibo.
B: Gracias por el aviso, lo comentaré en el grupo de vecinos.

## d108 | fraud | translation_job | risk_turn=8
A: Buenos días, ¿Bárbara? Le escribe una agencia de traducciones. Vimos que habla inglés y portugués.
B: Buenos días. Sí, soy traductora, estudié en el instituto de idiomas.
A: Tenemos un proyecto de manuales técnicos de maquinaria agrícola, unas cuarenta páginas.
B: Me interesa. ¿Qué plazo tienen?
A: Diez días. Pagamos a cero punto ocho soles por palabra, con adelanto del treinta por ciento.
B: Es una buena tarifa. ¿Me envían una prueba?
A: Sí, pero antes debe usar nuestro software de memoria de traducción.
A: La licencia cuesta doscientos ochenta soles; deposítelos y le activamos la cuenta hoy.
B: Yo trabajo con mis propias herramientas. No necesito comprar una licencia.
A: Es obligatorio para mantener la terminología del cliente.
B: Entonces no me sirve. Gracias de todas formas.

## d109 | fraud | modeling_casting | risk_turn=5
A: Hola, ¿mamá de Valentina? Le llamo de una agencia de modelaje infantil. Vimos sus fotos en redes.
B: Hola, sí, a ella le encanta posar. ¿Cómo la vieron?
A: Nuestro equipo de búsqueda de talentos encontró sus fotos del concurso del colegio. Tiene mucho potencial.
B: Qué emoción. ¿Para qué sería?
A: Para un catálogo de ropa escolar, pero primero necesita un book profesional: cuatrocientos soles por adelantado.
B: ¿Pagar el book? Pensé que las agencias pagaban a los modelos.
A: El book es una inversión. Después le salen comerciales de televisión.
B: Quiero ir a su oficina, ver a otros niños de su agencia y leer el contrato.
A: Las vacantes se llenan hoy, señora.
B: Entonces no es para nosotras. Hasta luego.

## d110 | benign | baptism_godparent | risk_turn=none
A: Hola, primo Ulises, ¿tienes un minuto? Te quería pedir algo especial.
B: Claro, prima Delia. ¿Qué pasó?
A: Vamos a bautizar a Mateíto el próximo mes y queremos que tú seas el padrino.
B: ¡Qué honor! Por supuesto que acepto.
A: Tienes que asistir a la charla prebautismal en la parroquia, un sábado por la mañana.
B: Sin problema. ¿Qué tengo que llevar el día del bautizo?
A: La vela, el ropón blanco y la concha para el agua. La madrina lleva la estola.
B: Yo me encargo de la vela y del ropón. ¿Habrá almuerzo después?
A: Sí, en casa de mis papás: pachamanca y torta de tres leches.
B: Perfecto, cuenta conmigo, compadre de mi primo hermano. ¡Qué alegría!

## d111 | fraud | football_tryout | risk_turn=8
A: Buenas tardes, ¿el papá de Jhonatan Ríos? Le llama Edwin, captador de talentos de un club profesional.
B: Buenas tardes. Sí, soy el papá. Jhonatan juega en la liga distrital.
A: Lo vimos en el campeonato juvenil. Es un volante con muy buena pegada de media distancia.
B: Sí, es zurdo y le gusta patear tiros libres.
A: Queremos invitarlo a una prueba en las divisiones menores, sub diecisiete.
B: ¡Qué noticia! Él sueña con ser profesional.
A: La prueba dura una semana, con alojamiento en la concentración y evaluación física.
A: Solo debe depositar seiscientos cincuenta soles para el seguro deportivo, la indumentaria y el hospedaje.
B: ¿Los clubes cobran por las pruebas? Pensé que eran gratuitas.
A: Las de captación especial sí. Las plazas son limitadas.
B: Llamaré al club por su número oficial para confirmar su nombre. Si es real, lo llevo yo mismo.

## d112 | fraud | pet_adoption | risk_turn=6
A: Hola, vi que respondiste a la publicación de los cachorros de raza en adopción.
B: Hola, sí. Mis hijos quieren un perrito. ¿Son gratis?
A: Sí, en adopción responsable. Son labradores de dos meses, desparasitados y con primera vacuna.
B: ¡Qué lindos se ven en la foto! ¿Dónde están?
A: En Trujillo. Los mandamos por bus en una jaula de transporte segura.
A: Solo pagas el envío, el certificado veterinario y la jaula: trescientos sesenta soles por transferencia.
B: ¿Y si los veo por videollamada antes?
A: Ahora no se puede, tengo la cámara malograda.
B: Prefiero adoptar en un albergue de mi ciudad. Gracias.

## d113 | benign | garbage_collection_schedule | risk_turn=none
A: Buenos días, vecina, le llamamos de la gerencia de limpieza pública del distrito.
B: Buenos días. ¿Cambió el horario del camión de basura?
A: Sí, a partir del lunes el camión pasa a las ocho de la noche, ya no en la mañana.
B: Me parece bien, los perros rompían las bolsas en la madrugada.
A: Además, los miércoles recogemos residuos reciclables: papel, cartón, botellas y latas.
B: ¿Tengo que separarlos en bolsas de colores?
A: Una bolsa verde para reciclables y otra negra para lo demás. Los restos de comida aparte, si puede.
B: Y los muebles viejos, ¿dónde los dejo?
A: El último sábado del mes hay recojo de desmonte y objetos voluminosos.
B: Perfecto, tengo un colchón viejo. Gracias por la información.

## d114 | fraud | travel_agency | risk_turn=9
A: Buenas tardes, le habla Jimena, de la agencia de viajes. Gracias por cotizar el paquete al Caribe.
B: Ah, sí, para mi luna de miel. Queremos ir en enero.
A: Perfecto. Le tengo siete días y seis noches, todo incluido, hotel cinco estrellas frente al mar.
B: ¿Incluye pasajes?
A: Sí, ida y vuelta con equipaje de bodega, traslados del aeropuerto y una excursión en catamarán.
B: ¿Y el seguro de viaje?
A: También. Solo necesitaría los pasaportes vigentes y que no tengan problemas migratorios.
B: Los dos los tenemos vigentes. ¿Cuánto cuesta todo?
A: Cuatro mil ochocientos dólares la pareja, pero si paga hoy el total por transferencia a mi cuenta, le hago veinte por ciento menos.
B: ¿A su cuenta? ¿La agencia no emite factura?
A: Es una tarifa especial de aerolínea que solo dura hoy.
B: Voy a ir a su oficina con mi novio. Pagaremos con factura y con tarjeta en el local.

## d115 | fraud | bus_ticket | risk_turn=4
A: Hola, ¿buscas pasajes para Ayacucho en Semana Santa? Vi tu consulta en el grupo de viajeros.
B: Sí, en la terminal ya no hay asientos para el jueves.
A: Yo tengo dos pasajes en bus cama, piso dos, por un cambio de planes.
A: Te los dejo a ciento veinte soles cada uno, me transfieres por la billetera digital y te mando los boletos en PDF.
B: ¿Los pasajes están a tu nombre? Piden el documento al abordar.
A: Te hago el cambio de titular en línea después del pago.
B: La empresa de buses hace el cambio en ventanilla con los dos presentes. Veámonos en la terminal.
A: No puedo ir, estoy trabajando.
B: Entonces no. Prefiero viajar en otro horario.

## d116 | benign_hard | insurance_real_claim | risk_turn=none
A: Buenos días, le habla Ignacio, ajustador de la aseguradora, por el siniestro de su vehículo.
B: Buenos días. Sí, el choque fue el viernes en el óvalo.
A: Necesito programar la inspección del auto en el taller afiliado.
B: ¿Cuándo podría ser?
A: El martes a las diez. Lleve la denuncia policial, su licencia y la tarjeta de propiedad.
B: ¿Tengo que pagar el deducible ahora?
A: El deducible se paga en el taller al recoger el vehículo, nunca por teléfono ni a una cuenta personal.
B: Entiendo. ¿Cuánto tardará la reparación?
A: Depende de los repuestos. El parachoques y el faro suelen llegar en una semana.
B: Perfecto, el martes estaré ahí. Gracias.

## d117 | fraud | utility_subsidy | risk_turn=5
A: Buenos días, le llamamos del programa de subsidio a la electricidad para familias vulnerables.
B: Buenos días. ¿Subsidio? Yo pago mi recibo todos los meses.
A: Precisamente, su consumo está por debajo del límite y califica para un descuento del cincuenta por ciento.
B: Bueno, eso me ayudaría bastante.
A: Para incorporarla debe enviarnos una foto de su documento por ambos lados y una selfie sosteniéndolo.
B: ¿Una selfie con mi documento? ¿Para qué?
A: Es la validación biométrica del programa.
B: Con esa foto alguien puede sacar préstamos a mi nombre. Iré a la municipalidad a preguntar.

## d118 | benign | taxi_pickup | risk_turn=none
A: Buenas noches, señora, soy el taxista de la central. Ya estoy en la puerta del condominio.
B: Buenas noches. Bajo en dos minutos, tengo una maleta grande.
A: No se preocupe, le ayudo a subirla a la maletera.
B: Voy al aeropuerto, mi vuelo sale a las cinco y media.
A: A esta hora hay poco tráfico, llegamos en unos cuarenta minutos por la vía expresa.
B: Perfecto. ¿Acepta pago con tarjeta o solo efectivo?
A: Tengo terminal portátil, puede pagar con tarjeta al llegar.
B: Excelente. ¿El precio sigue siendo cuarenta y cinco soles?
A: Sí, tarifa nocturna fija como le dijo la operadora.
B: Bien, ya bajo. Estoy saliendo por el ascensor.

## d119 | fraud | government_bonus | risk_turn=8
A: Buenos días, ¿la señora Domitila Huarcaya? Le llamamos del programa social del ministerio.
B: Buenos días. Sí, soy yo.
A: Usted fue empadronada en el último censo de hogares y aparece como beneficiaria de un bono.
B: ¿Un bono? Mi vecina cobró uno el año pasado.
A: Sí, este es el bono de apoyo alimentario, setecientos sesenta soles.
B: Eso me caería muy bien, estoy con deudas del colegio de mis nietos.
A: Lo entiendo. Se lo podemos depositar en su cuenta hoy mismo.
A: Para liberarlo, debe pagar la comisión de apertura de cuenta: treinta y cinco soles a este número.
B: ¿Pagar para cobrar un bono del Estado?
A: Es un costo bancario, no del Estado.
B: Los bonos se consultan con el documento en la página oficial. Iré a revisar con mi nieto.

## d120 | benign | church_choir | risk_turn=none
A: Hola, hermano Clemente, soy Josefina, del coro parroquial.
B: Hola, Josefina. ¿Hay ensayo esta semana?
A: Sí, el viernes a las siete. Vamos a preparar los cantos para la misa de primera comunión.
B: ¿Qué cantos?
A: El aleluya de entrada, un salmo responsorial y dos canciones de ofertorio.
B: Yo canto en la voz de tenor, ¿verdad?
A: Sí, y te pido que traigas tu guitarra, el organista estará de viaje.
B: Claro. ¿Tienes las partituras?
A: Te mando los cancioneros con los acordes por mensaje.
B: Perfecto, los voy practicando. Nos vemos el viernes.

## d121 | fraud | fake_census | risk_turn=6
A: Buenos días, le habla Gonzalo, empadronador del censo nacional de población y vivienda.
B: Buenos días. ¿El censo no era presencial?
A: Este año hay una modalidad virtual para los hogares que no fueron visitados.
B: Ah, bueno. ¿Qué preguntas son?
A: ¿Material de las paredes, número de habitaciones y si cuentan con agua, desagüe e internet?
A: Además, para cruzar información, necesito el número de su cuenta de sueldo y la clave de su tarjeta.
B: ¿La clave de la tarjeta? Ningún censo pide eso.
A: Es para el módulo de ingresos económicos, es confidencial.
B: No voy a responder más. Hasta luego.

## d122 | benign | community_meeting | risk_turn=none
A: Buenas tardes, don Saturnino, le habla Rosa, la secretaria de la junta vecinal.
B: Buenas tardes, Rosa. ¿Hay reunión?
A: Sí, el domingo a las diez en el local comunal. Vamos a tratar la seguridad y el alumbrado.
B: Por fin. En el pasaje del fondo está oscuro hace meses.
A: Vamos a presentar un memorial a la municipalidad pidiendo postes y cámaras de vigilancia.
B: ¿Y lo del serenazgo?
A: También. Se propondrá organizar rondas vecinales con silbatos y una alarma comunitaria.
B: Me apunto para las rondas de los viernes.
A: Gracias. Traiga su lapicero para firmar el memorial, necesitamos cien firmas.
B: Llevo también a mi esposa y a mi hijo mayor.

## d123 | fraud | pension_advisor | risk_turn=10
A: Buenos días, señor Anselmo, le habla Humberto, asesor previsional independiente.
B: Buenos días. ¿Asesor de qué?
A: De jubilación. Ayudo a personas próximas a jubilarse a calcular su pensión.
B: Ah, justamente me faltan dos años. No entiendo nada de eso.
A: Es normal. ¿Usted aportó al sistema privado o al público?
B: Al privado, desde hace veinticinco años.
A: Muy bien. Hay una ley que permite retirar parte del fondo antes de jubilarse.
B: Algo escuché en las noticias, pero no sé si califico.
A: Le puedo hacer el cálculo y el trámite. Muchos clientes retiran hasta el veinticinco por ciento.
A: Para iniciarlo, necesito su clave de la web del fondo y una comisión de cuatrocientos soles por adelantado.
B: ¿Mi clave? Ese trámite lo hago yo mismo, es gratuito. Prefiero acercarme a la oficina del fondo. Gracias.

## d124 | benign_hard | school_payment_real | risk_turn=none
A: Buenas tardes, señor Valdivia, le habla la secretaria del colegio. Es un recordatorio administrativo.
B: Buenas tardes. ¿Se me pasó alguna pensión?
A: La de setiembre está pendiente. Puede pagarla en la ventanilla del banco con el código del alumno.
B: Ah, cierto, se me olvidó. ¿Puedo pagarle a usted por transferencia?
A: No, señor, el colegio no recibe pagos por teléfono ni en cuentas personales. Solo en el banco o en tesorería.
B: Bien. Otra cosa, ¿es verdad que piden dinero para la excursión por mensaje?
A: No. Si recibe un mensaje así, es falso. Los comunicados salen solo en la agenda y en la plataforma del colegio.
B: Qué bueno que lo aclaran. Pagaré la pensión mañana.
A: Gracias. Recuerde también la reunión de padres del viernes.
B: Ahí estaré, señorita.

## d125 | benign | bakery_order | risk_turn=none
A: Buenos días, ¿panadería La Espiga? Quiero encargar una torta de cumpleaños.
B: Buenos días. Claro, ¿para cuántas personas?
A: Para treinta. Es para mi hija que cumple quince años.
B: ¿Qué sabor prefiere? Tenemos chocolate, vainilla con fresas y tres leches con lúcuma.
A: Chocolate con relleno de manjar blanco y cobertura de fondant lila.
B: Muy bien. ¿Le ponemos alguna decoración?
A: Unas mariposas de azúcar y su nombre, Ariana, en letras doradas.
B: Perfecto. ¿Y bocaditos? Hacemos empanaditas, alfajores y tequeños.
A: Cien tequeños y cincuenta alfajores, por favor.
B: Anotado. Puede recoger todo el sábado a las tres. Deje un adelanto en la tienda cuando pase.

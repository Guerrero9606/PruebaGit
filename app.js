async function obtenerDatos() {
  const { data, error } = await supabaseClient
    .from("calificaciones")
    .select("*")
    .limit(5);

  if (error) {
    console.error("Error:", error);
  } else {
    console.log("Datos:", data);

    if (data.length > 0) {
      console.log("Columnas detectadas:", Object.keys(data[0]));
    }
  }
}

obtenerDatos();
<%*
// Crea un borrador de comentario sobre la nota abierta, sin escribir nada en ella.
// El vigilante (docsmd-comentarios.service) lo convierte en comentario y pide la corrección.
const src = tp.config.active_file;
if (!src || !src.path.startsWith("Humano/Estudio/")) {
  new Notice("Abre primero una nota de Humano/Estudio para comentarla.");
} else {
  const texto = await tp.system.prompt("¿Qué hay que corregir o añadir en «" + src.basename + "»?", "", false, true);
  if (texto && texto.trim()) {
    const nombre = "Borrador " + tp.date.now("YYYY-MM-DD HHmmss");
    const contenido = "---\nnota: \"[[" + src.path.replace(/\.md$/, "") + "]]\"\n---\n" + texto.trim() + "\n";
    await app.vault.create("Humano/Comentarios/" + nombre + ".md", contenido);
    new Notice("Comentario enviado. El agente lo aplicará en unos minutos.");
  }
}
-%>

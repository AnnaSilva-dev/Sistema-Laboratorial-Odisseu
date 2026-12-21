const layoutPrincipal = document.getElementById("layoutPrincipal");
const btnRecolher = document.getElementById("btnRecolher");
const iconeRecolher = document.getElementById("iconeRecolher");

btnRecolher.addEventListener("click", function () {
    const recolhida = layoutPrincipal.classList.toggle("sidebar-recolhida");

    if (recolhida) {
        iconeRecolher.className = "bi bi-chevron-right";
    } else {
        iconeRecolher.className = "bi bi-chevron-left";
    }
});

function aplicarTema(tema) {
    document.body.classList.remove("modo-claro", "modo-escuro");
    document.body.classList.add(tema === "claro" ? "modo-claro" : "modo-escuro");

    localStorage.setItem("tema", tema);
    atualizarBotoesTema();
}

function atualizarBotoesTema() {
    const temaAtual = localStorage.getItem("tema");

    const btnClaro = document.getElementById("btn-tema-claro");
    const btnEscuro = document.getElementById("btn-tema-escuro");
    const btnTema = document.getElementById("btn-tema");

    if (btnClaro && btnEscuro) {
        const iconeTemaClaro = btnClaro.querySelector("i");
        const iconeTemaEscuro = btnEscuro.querySelector("i");

        if (iconeTemaClaro && iconeTemaEscuro) {
            iconeTemaClaro.classList.toggle("bi-circle-fill", temaAtual === "claro");
            iconeTemaClaro.classList.toggle("bi-circle", temaAtual !== "claro");

            iconeTemaEscuro.classList.toggle("bi-circle-fill", temaAtual !== "claro");
            iconeTemaEscuro.classList.toggle("bi-circle", temaAtual === "claro");
        }
    }

    if (btnTema) {
        const iconeTema = btnTema.querySelector("i");

        if (iconeTema) {
            iconeTema.classList.toggle("bi-sun", temaAtual === "claro");
            iconeTema.classList.toggle("bi-moon", temaAtual !== "claro");
        }
    }
}

function temas() {
    document.addEventListener("click", function (event) {
        const btnClaro = event.target.closest("#btn-tema-claro");
        const btnEscuro = event.target.closest("#btn-tema-escuro");
        const btnTema = event.target.closest("#btn-tema");

        if (btnClaro) {
            aplicarTema("claro");
        }

        if (btnEscuro) {
            aplicarTema("escuro");
        }

        if (btnTema) {
            const temaAtual = localStorage.getItem("tema");
            aplicarTema(temaAtual === "escuro" ? "claro" : "escuro");
        }
    });

    aplicarTema(localStorage.getItem("tema") || "escuro");
}

function paciente() {
    const elementoPaciente = document.querySelector("#paciente");

    if (elementoPaciente && !elementoPaciente.tomselect) {
        new TomSelect(elementoPaciente, {
            placeholder: "Digite o nome do paciente",
            searchField: ["text"],
            create: false
        });
    }
}

function iniciarEvento() {
    if (iniciarEvento.registrado) return;

    iniciarEvento.registrado = true;

    document.addEventListener("change", function (event) {
        const elemento = event.target;

        const grupoExames = elemento.closest(".exames-all");
        const grupoPaciente = elemento.closest(".grupo_paciente");

        const grupo = grupoExames || grupoPaciente;

        if (!grupo) return;

        const mestre = grupo.querySelector(".selecionar_todos");

        if (!mestre) return;

        const resultados = grupo.querySelectorAll(
            grupoExames
                ? 'input[name="exames"]'
                : 'input[name="resultados"]'
        );

        if (elemento === mestre) {
            resultados.forEach(resultado => {
                resultado.checked = mestre.checked;
            });
        } else {
            const todosMarcados =
                resultados.length > 0 &&
                Array.from(resultados).every(resultado => resultado.checked);

            mestre.checked = todosMarcados;
        }

        grupo.classList.toggle(
            "grupo_selecionado",
            mestre.checked
        );
    });
}

function atualizarLinkAtivo() {
    const links = document.querySelectorAll(".navegacao a");
    const paginaAtual = window.location.pathname;

    links.forEach(link => {
        link.classList.remove("active");

        const linkUrl = new URL(link.href).pathname;

        if (linkUrl === paginaAtual) {
            link.classList.add("active");
        }
    });
}

function mascaras() {
    if (!mascaras.registrado) {
        mascaras.registrado = true;

        document.addEventListener("input", function (event) {
            const elemento = event.target;

            if (elemento.matches(".cpf")) {
                let v = elemento.value.replace(/\D/g, "").slice(0, 11);

                v = v.replace(/^(\d{3})(\d)/, "$1.$2");
                v = v.replace(/^(\d{3})\.(\d{3})(\d)/, "$1.$2.$3");
                v = v.replace(/\.(\d{3})(\d)/, ".$1-$2");

                elemento.value = v;
            }

            if (elemento.matches(".cns")) {
                let v = elemento.value.replace(/\D/g, "").slice(0, 15);

                v = v.replace(/(\d{3})(\d)/, "$1 $2");
                v = v.replace(/(\d{3}) (\d{4})(\d)/, "$1 $2 $3");
                v = v.replace(/(\d{3}) (\d{4}) (\d{4})(\d)/, "$1 $2 $3 $4");

                elemento.value = v;
            }

            if (elemento.matches(".telefone")) {
                let v = elemento.value.replace(/\D/g, "").slice(0, 11);

                if (v.length <= 2) {
                    v = "(" + v;
                } else if (v.length <= 7) {
                    v = "(" + v.slice(0, 2) + ") " + v.slice(2);
                } else {
                    v = "(" + v.slice(0, 2) + ") " + v.slice(2, 7) + "-" + v.slice(7);
                }

                elemento.value = v;
            }
        });
    }

    document.querySelectorAll(".cpf, .cns, .telefone").forEach(elemento => {
        if (elemento.tagName === "INPUT") return;

        let v = elemento.textContent.replace(/\D/g, "");

        if (elemento.matches(".cpf") && v.length === 11) {
            elemento.textContent = v.replace(
                /(\d{3})(\d{3})(\d{3})(\d{2})/,
                "$1.$2.$3-$4"
            );
        }

        if (elemento.matches(".cns") && v.length === 15) {
            elemento.textContent = v.replace(
                /(\d{3})(\d{4})(\d{4})(\d{4})/,
                "$1 $2 $3 $4"
            );
        }

        if (elemento.matches(".telefone")) {
            if (v.length === 11) {
                elemento.textContent = v.replace(
                    /(\d{2})(\d{5})(\d{4})/,
                    "($1) $2-$3"
                );
            } else if (v.length === 10) {
                elemento.textContent = v.replace(
                    /(\d{2})(\d{4})(\d{4})/,
                    "($1) $2-$3"
                );
            }
        }
    });
}

function iniciarEventos() {
    paciente();
    iniciarEvento();
    mascaras();
}

let acaoPendente = null;
let formularioLiberado = null;

function actions() {
    document.addEventListener("click", function (event) {
        const olhoSenha = event.target.closest?.("#olhoSenha");

        if (olhoSenha) {
            const senha = document.getElementById("senha");

            if (senha) {
                if (senha.type === "password") {
                    senha.type = "text";
                    olhoSenha.classList.remove("fa-eye");
                    olhoSenha.classList.add("fa-eye-slash");
                } else {
                    senha.type = "password";
                    olhoSenha.classList.remove("fa-eye-slash");
                    olhoSenha.classList.add("fa-eye");
                }
            }
        }

        const link = event.target.closest?.("a[data-confirm]");

        if (link) {
            event.preventDefault();

            acaoPendente = function () {
                window.location.href = link.href;
            };

            abrirConfirmacao(link);
        }

        const botaoConfirmar = event.target.closest?.("#confirmarAcao");

        if (botaoConfirmar && acaoPendente) {
            const executar = acaoPendente;
            acaoPendente = null;

            const elementoModal = document.getElementById("modalConfirmacao");

            if (elementoModal && window.bootstrap) {
                bootstrap.Modal.getOrCreateInstance(elementoModal).hide();
            }

            executar();
        }
    });

    document.addEventListener("submit", function (event) {
        const formulario = event.target;

        if (!formulario.matches("form[data-confirm]")) return;

        if (formularioLiberado === formulario) {
            formularioLiberado = null;
            return;
        }

        const elementoModal = document.getElementById("modalConfirmacao");

        if (!elementoModal || !window.bootstrap) return;

        event.preventDefault();

        const botao = event.submitter;

        acaoPendente = function () {
            formularioLiberado = formulario;

            if (botao) {
                formulario.requestSubmit(botao);
            } else {
                formulario.requestSubmit();
            }
        };

        abrirConfirmacao(formulario);
    });
}

function abrirConfirmacao(elemento) {
    const elementoModal = document.getElementById("modalConfirmacao");

    if (!elementoModal || !window.bootstrap) return;

    const mensagem = elementoModal.querySelector("#mensagemConfirmacao");
    const titulo = elementoModal.querySelector("#tituloConfirmacao");
    const botaoConfirmar = elementoModal.querySelector("#confirmarAcao");

    if (!mensagem || !titulo || !botaoConfirmar) return;

    titulo.textContent = elemento.dataset.confirmTitle || "Confirmar ação";
    mensagem.textContent = elemento.dataset.confirm;
    botaoConfirmar.textContent = elemento.dataset.confirmButton || "Confirmar";

    bootstrap.Modal.getOrCreateInstance(elementoModal).show();
}

let atualizando = false;

function atualizarConteudo() {
    if (window.location.pathname !== "/") return;
    if (atualizando) return;

    const elementoConteudo = document.querySelector(".content-base");
    const elementoConfig = document.querySelector(".config");

    if (!elementoConteudo && !elementoConfig) return;

    function usuarioInteragindo() {
        const ativo = document.activeElement;

        return (
            ativo?.closest?.(".content-base, .config") ||
            false
        );
    }

    if (usuarioInteragindo()) return;

    atualizando = true;

    fetch(window.location.href, {
        cache: "no-store",
        headers: {
            "X-Requested-With": "XMLHttpRequest"
        }
    })
        .then(response => {
            if (!response.ok) {
                throw new Error("Erro ao atualizar a página");
            }

            return response.text();
        })
        .then(html => {
            if (usuarioInteragindo()) return;

            const documento = new DOMParser().parseFromString(html, "text/html");

            const novoConteudo = documento.querySelector(".content-base");
            const novaConfig = documento.querySelector(".config");

            if (elementoConteudo && novoConteudo) {
                elementoConteudo.replaceChildren(
                    ...Array.from(novoConteudo.childNodes).map(node =>
                        document.importNode(node, true)
                    )
                );
            }

            if (
                elementoConfig &&
                novaConfig &&
                !elementoConteudo?.contains(elementoConfig)
            ) {
                elementoConfig.replaceChildren(
                    ...Array.from(novaConfig.childNodes).map(node =>
                        document.importNode(node, true)
                    )
                );
            }

            iniciarEventos();
            atualizarLinkAtivo();
            atualizarBotoesTema();
        })
        .catch(erro => console.error(erro))
        .finally(() => {
            atualizando = false;
        });
}

document.addEventListener("DOMContentLoaded", function () {
    temas();
    actions();
    iniciarEventos();
    atualizarLinkAtivo();

    setInterval(atualizarConteudo, 10000);
});

lucide.createIcons();
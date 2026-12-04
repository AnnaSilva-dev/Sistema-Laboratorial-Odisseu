
const btnClaro = document.getElementById("btn-tema-claro");
const btnEscuro = document.getElementById("btn-tema-escuro");
const btnTema = document.getElementById("btn-tema");

function aplicarTema(tema) {
    if (tema === "claro") {
        document.body.classList.remove("modo-escuro");
        document.body.classList.add("modo-claro");
    } else {
        document.body.classList.remove("modo-claro");
        document.body.classList.add("modo-escuro");
    }

    localStorage.setItem("tema", tema);
    atualizarBotoesTema();
}

function atualizarBotoesTema() {
    const temaAtual = localStorage.getItem("tema");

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
    if (btnClaro) {
        btnClaro.addEventListener("click", function () {
            aplicarTema("claro");
        });
    }

    if (btnEscuro) {
        btnEscuro.addEventListener("click", function () {
            aplicarTema("escuro");
        });
    }

    if (btnTema) {
        btnTema.addEventListener("click", function () {
            const temaAtual = localStorage.getItem("tema");
            aplicarTema(temaAtual === "escuro" ? "claro" : "escuro");
        });
    }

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
    document.querySelectorAll(".exames-all").forEach(function (grupo) {
        const mestre = grupo.querySelector(".selecionar_todos");
        const exames = grupo.querySelectorAll('input[name="exames"]');

        if (!mestre) return;

        mestre.addEventListener("change", function () {
            exames.forEach(function (exame) {
                exame.checked = mestre.checked;
            });

            grupo.classList.toggle("grupo_selecionado", mestre.checked);
        });

        exames.forEach(function (exame) {
            exame.addEventListener("change", function () {
                const todosMarcados =
                    exames.length > 0 &&
                    Array.from(exames).every(exame => exame.checked);

                mestre.checked = todosMarcados;
                grupo.classList.toggle("grupo_selecionado", todosMarcados);
            });
        });
    });

    document.querySelectorAll(".grupo_paciente").forEach(function (grupo) {
        const mestre = grupo.querySelector(".selecionar_todos");
        const resultados = grupo.querySelectorAll('input[name="resultados"]');

        if (!mestre) return;

        mestre.addEventListener("change", function () {
            resultados.forEach(function (resultado) {
                resultado.checked = mestre.checked;
            });

            grupo.classList.toggle("grupo_selecionado", mestre.checked);
        });

        resultados.forEach(function (resultado) {
            resultado.addEventListener("change", function () {
                const todosMarcados =
                    resultados.length > 0 &&
                    Array.from(resultados).every(resultado => resultado.checked);

                mestre.checked = todosMarcados;
                grupo.classList.toggle("grupo_selecionado", todosMarcados);
            });
        });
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
    const cpf = document.querySelector(".cpf");

    if (cpf) {
        cpf.addEventListener("input", function (e) {
            let v = e.target.value.replace(/\D/g, "");

            v = v.replace(/^(\d{3})(\d)/, "$1.$2");
            v = v.replace(/^(\d{3})\.(\d{3})(\d)/, "$1.$2.$3");
            v = v.replace(/\.(\d{3})(\d)/, ".$1-$2");

            e.target.value = v.slice(0, 14);
        });
    }

    const cns = document.querySelector(".cns");

    if (cns) {
        cns.addEventListener("input", function (e) {
            let v = e.target.value.replace(/\D/g, "").slice(0, 15);

            v = v.replace(/(\d{3})(\d)/, "$1 $2");
            v = v.replace(/(\d{3}) (\d{4})(\d)/, "$1 $2 $3");
            v = v.replace(/(\d{3}) (\d{4}) (\d{4})(\d)/, "$1 $2 $3 $4");

            e.target.value = v;
        });
    }

    const telefone = document.querySelector(".telefone");

    if (telefone) {
        telefone.addEventListener("input", function (e) {
            let v = e.target.value.replace(/\D/g, "").slice(0, 11);

            if (v.length <= 2) {
                v = "(" + v;
            } else if (v.length <= 7) {
                v = "(" + v.slice(0, 2) + ") " + v.slice(2);
            } else {
                v = "(" + v.slice(0, 2) + ") " + v.slice(2, 7) + "-" + v.slice(7);
            }

            e.target.value = v;
        });
    }

    document.querySelectorAll(".cpf").forEach(elemento => {
        let v = elemento.textContent.replace(/\D/g, "");

        if (v.length === 11) {
            elemento.textContent = v.replace(
                /(\d{3})(\d{3})(\d{3})(\d{2})/,
                "$1.$2.$3-$4"
            );
        }
    });

    document.querySelectorAll(".cns").forEach(elemento => {
        let v = elemento.textContent.replace(/\D/g, "");

        if (v.length === 15) {
            elemento.textContent = v.replace(
                /(\d{3})(\d{4})(\d{4})(\d{4})/,
                "$1 $2 $3 $4"
            );
        }
    });

    document.querySelectorAll(".telefone").forEach(elemento => {
        let v = elemento.textContent.replace(/\D/g, "");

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
    });
}

function iniciarEventos() {
    paciente();
    iniciarEvento();
    mascaras();
}

function actions() {
    document.addEventListener("click", function (event) {
        const olhoSenha = event.target.closest("#olhoSenha");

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
    });

    const elementoModal = document.getElementById("modalConfirmacao");

    if (!elementoModal || !window.bootstrap) {
        return;
    }

    const modal = bootstrap.Modal.getOrCreateInstance(elementoModal);
    const mensagem = document.getElementById("mensagemConfirmacao");
    const titulo = document.getElementById("tituloConfirmacao");
    const botaoConfirmar = document.getElementById("confirmarAcao");

    if (!mensagem || !titulo || !botaoConfirmar) {
        return;
    }

    let acaoPendente = null;
    let formularioLiberado = null;

    document.addEventListener("submit", function (event) {
        const formulario = event.target;

        if (!formulario.matches("form[data-confirm]")) {
            return;
        }

        if (formularioLiberado === formulario) {
            formularioLiberado = null;
            return;
        }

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

        titulo.textContent = formulario.dataset.confirmTitle || "Confirmar ação";
        mensagem.textContent = formulario.dataset.confirm;
        botaoConfirmar.textContent = formulario.dataset.confirmButton || "Confirmar";

        modal.show();
    });

    document.addEventListener("click", function (event) {
        const link = event.target.closest("a[data-confirm]");

        if (!link) {
            return;
        }

        event.preventDefault();

        const destino = link.href;

        acaoPendente = function () {
            window.location.href = destino;
        };

        titulo.textContent = link.dataset.confirmTitle || "Confirmar ação";
        mensagem.textContent = link.dataset.confirm;
        botaoConfirmar.textContent = link.dataset.confirmButton || "Confirmar";

        modal.show();
    });

    botaoConfirmar.addEventListener("click", function () {
        if (!acaoPendente) {
            return;
        }

        const executar = acaoPendente;
        acaoPendente = null;
        modal.hide();
        executar();
    });

    elementoModal.addEventListener("hidden.bs.modal", function () {
        acaoPendente = null;
    });
}

function atualizarConteudo() {
    const elementoConteudo = document.querySelector(".content-base");
    const elementoConfig = document.querySelector(".config");

    if (
        document.activeElement.closest?.(".content-base, .config")
    ) {
        return;
    }

    fetch(window.location.href, { cache: "no-store" })
        .then(response => {
            if (!response.ok) {
                throw new Error("Erro ao atualizar a página");
            }

            return response.text();
        })
        .then(html => {
            const documento = new DOMParser().parseFromString(html, "text/html");

            if (elementoConteudo) {
                const novoConteudo = documento.querySelector(".content-base");

                if (novoConteudo) {
                    elementoConteudo.innerHTML = novoConteudo.innerHTML;
                }
            }

            if (elementoConfig) {
                const novaConfig = documento.querySelector(".config");

                if (novaConfig) {
                    elementoConfig.innerHTML = novaConfig.innerHTML;
                }
            }

            iniciarEventos();
            atualizarLinkAtivo();
        })
        .catch(erro => console.error(erro));
}

document.addEventListener("DOMContentLoaded", function () {
    temas();
    actions();
    iniciarEventos();
    atualizarLinkAtivo();

    setInterval(atualizarConteudo, 10000);
});

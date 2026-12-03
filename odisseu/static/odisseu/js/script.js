const temaSalvo = localStorage.getItem("tema");

const btnClaro = document.getElementById("btn-tema-claro");
const btnEscuro = document.getElementById("btn-tema-escuro");
const btnTema = document.getElementById("btn-tema");

setInterval(() => {
    fetch(window.location.pathname)
        .then(response => response.text())
        .then(html => {
            const documento = new DOMParser().parseFromString(html, "text/html");

            document.querySelector(".base").innerHTML =
                documento.querySelector(".base").innerHTML;
        });
}, 10000);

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

        if (temaAtual === "claro") {

            iconeTemaClaro.classList.replace("bi-circle", "bi-circle-fill");
            iconeTemaEscuro.classList.replace("bi-circle-fill", "bi-circle");

        } else {

            iconeTemaEscuro.classList.replace("bi-circle", "bi-circle-fill");
            iconeTemaClaro.classList.replace("bi-circle-fill", "bi-circle");

        }
    }


    if (btnTema) {

        const iconeTema = btnTema.querySelector("i");

        if (temaAtual === "claro") {

            iconeTema.classList.replace("bi-moon", "bi-sun");

        } else {

            iconeTema.classList.replace("bi-sun", "bi-moon");

        }
    }
}


if (temaSalvo === "claro") {

    aplicarTema("claro");

} else {

    aplicarTema("escuro");

}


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

        if (temaAtual === "escuro") {

            aplicarTema("claro");

        } else {

            aplicarTema("escuro");

        }

    });

}

const paciente = document.querySelector("#paciente");

if (paciente) {
    new TomSelect(paciente, {
        placeholder: "Digite o nome do paciente",
        searchField: ["text"],
        create: false
    });
}
document.addEventListener("DOMContentLoaded", function () {

    // Pagina de exames
    document.querySelectorAll(".exames-all").forEach(function (grupo) {

        const mestre = grupo.querySelector(".selecionar_todos");
        const exames = grupo.querySelectorAll('input[name="exames"]');

        if (!mestre) return;

        mestre.addEventListener("change", function () {

            exames.forEach(function (exame) {
                exame.checked = mestre.checked;
            });

            grupo.classList.toggle(
                "grupo_selecionado",
                mestre.checked
            );
        });

        exames.forEach(function (exame) {

            exame.addEventListener("change", function () {

                const todosMarcados =
                    exames.length > 0 &&
                    Array.from(exames).every(function (exame) {
                        return exame.checked;
                    });

                mestre.checked = todosMarcados;

                grupo.classList.toggle(
                    "grupo_selecionado",
                    todosMarcados
                );
            });

        });

    });


    // pag de liberar resultados
    document.querySelectorAll(".grupo_paciente").forEach(function (grupo) {

        const mestre = grupo.querySelector(".selecionar_todos");
        const resultados = grupo.querySelectorAll('input[name="resultados"]');

        if (!mestre) return;

        mestre.addEventListener("change", function () {

            resultados.forEach(function (resultado) {
                resultado.checked = mestre.checked;
            });

            grupo.classList.toggle(
                "grupo_selecionado",
                mestre.checked
            );
        });

        resultados.forEach(function (resultado) {

            resultado.addEventListener("change", function () {

                const todosMarcados =
                    resultados.length > 0 &&
                    Array.from(resultados).every(function (resultado) {
                        return resultado.checked;
                    });

                mestre.checked = todosMarcados;

                grupo.classList.toggle(
                    "grupo_selecionado",
                    todosMarcados
                );
            });

        });

    });

});

document.addEventListener('DOMContentLoaded', () => {

    const cpf = document.querySelector('.cpf');

    if (cpf) {
        cpf.addEventListener('input', (e) => {
            let v = e.target.value.replace(/\D/g, '');

            v = v.replace(/^(\d{3})(\d)/, '$1.$2');
            v = v.replace(/^(\d{3})\.(\d{3})(\d)/, '$1.$2.$3');
            v = v.replace(/\.(\d{3})(\d)/, '.$1-$2');

            e.target.value = v.slice(0, 14);
        });
    }


    const cns = document.querySelector('.cns');

    if (cns) {
        cns.addEventListener('input', (e) => {
            let v = e.target.value.replace(/\D/g, '').slice(0, 15);

            v = v.replace(/(\d{3})(\d)/, '$1 $2');
            v = v.replace(/(\d{3}) (\d{4})(\d)/, '$1 $2 $3');
            v = v.replace(/(\d{3}) (\d{4}) (\d{4})(\d)/, '$1 $2 $3 $4');

            e.target.value = v;
        });
    }


    const telefone = document.querySelector('.telefone');

    if (telefone) {
        telefone.addEventListener('input', (e) => {
            let v = e.target.value.replace(/\D/g, '').slice(0, 11);

            if (v.length <= 2) {
                v = '(' + v;
            } 
            else if (v.length <= 7) {
                v = '(' + v.slice(0, 2) + ') ' + v.slice(2);
            } 
            else {
                v = '(' + v.slice(0, 2) + ') ' + v.slice(2, 7) + '-' + v.slice(7);
            }

            e.target.value = v;
        });
    }

});
// mascara dos templates
document.querySelectorAll('.cpf').forEach(elemento => {
    let v = elemento.textContent.replace(/\D/g, '');
    if (v.length === 11) {
        elemento.textContent = v.replace(/(\d{3})(\d{3})(\d{3})(\d{2})/, '$1.$2.$3-$4');
    }
});

document.querySelectorAll('.cns').forEach(elemento => {
    let v = elemento.textContent.replace(/\D/g, '');
    if (v.length === 15) {
        elemento.textContent = v.replace(/(\d{3})(\d{4})(\d{4})(\d{4})/, '$1 $2 $3 $4');
    }
});

document.querySelectorAll('.telefone').forEach(elemento => {
    let v = elemento.textContent.replace(/\D/g, '');

    if (v.length === 11) {
        elemento.textContent = v.replace(/(\d{2})(\d{5})(\d{4})/, '($1) $2-$3');
    } else if (v.length === 10) {
        elemento.textContent = v.replace(/(\d{2})(\d{4})(\d{4})/, '($1) $2-$3');
    }
});

document.addEventListener("DOMContentLoaded", function () {

    const senha = document.getElementById("senha");
    const olhoSenha = document.getElementById("olhoSenha");

    if (senha && olhoSenha) {

        olhoSenha.addEventListener("click", function () {

            if (senha.type === "password") {

                senha.type = "text";

                olhoSenha.classList.remove("fa-eye");
                olhoSenha.classList.add("fa-eye-slash");

            } else {

                senha.type = "password";

                olhoSenha.classList.remove("fa-eye-slash");
                olhoSenha.classList.add("fa-eye");

            }

        });

    }

});

document.addEventListener("DOMContentLoaded", function () {
    const elementoModal = document.getElementById("modalConfirmacao");

    if (!elementoModal || !window.bootstrap) {
        return;
    }

    const modal = bootstrap.Modal.getOrCreateInstance(elementoModal);
    const mensagem = document.getElementById("mensagemConfirmacao");
    const titulo = document.getElementById("tituloConfirmacao");
    const botaoConfirmar = document.getElementById("confirmarAcao");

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
});
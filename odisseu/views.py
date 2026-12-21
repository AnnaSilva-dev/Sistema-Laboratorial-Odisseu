from django.db.models import Count, Q
from django.shortcuts import render, redirect, get_object_or_404
from .forms import PacienteForm, AgendamentoForm, ResultadoForm, UsuarioForm, UsuarioEdicaoForm
from .models import Paciente, Agendamento, Resultado, ResultadoParametro
from datetime import date, datetime, timezone, timedelta
from .exames import EXAMES, parametros_do_exame
from django.contrib.auth import authenticate, login as auth_login
from django.contrib.auth.models import User
from rolepermissions.roles import assign_role
from rolepermissions.decorators import has_permission_decorator
from django.contrib.auth.decorators import login_required
from .roles import Farmaceutico, Administrador, TecnicoLaboratorial, Recepcionista
from django.utils import timezone
from django.contrib import messages
from rolepermissions.checkers import has_role
from django.core.paginator import Paginator
from django.core.mail import send_mail
from django.core.mail import BadHeaderError
import logging
from django.urls import reverse
from urllib.parse import urlencode
import csv
from django.http import HttpResponse

logger = logging.getLogger(__name__)

@login_required
def index(request):
    hoje = timezone.localdate()

    pacientes_agendados = Agendamento.objects.filter(
        data=hoje
    ).values('paciente').distinct().count()

    resultados_pendentes = Agendamento.objects.filter(
        resultado__isnull=True
    ).count()

    exames_pendentes = Agendamento.objects.filter(
        resultado__isnull=True
    ).values('exame').distinct().count()


    inicio_mes = hoje.replace(day=1)
    if hoje.month == 12:
        inicio_prox_mes = date(hoje.year + 1, 1, 1)
    else:
        inicio_prox_mes = date(hoje.year, hoje.month + 1, 1)

    fim_mes_anterior = inicio_mes - timedelta(days=1)
    inicio_mes_anterior = fim_mes_anterior.replace(day=1)


    exames_mes = Agendamento.objects.filter(
        data__gte=inicio_mes,
        data__lt=inicio_prox_mes,
        resultado__isnull=False
    ).count()

    exames_mes_anterior = Agendamento.objects.filter(
        data__gte=inicio_mes_anterior,
        data__lt=inicio_mes,
        resultado__isnull=False
    ).count()

    if exames_mes_anterior > 0:
        variacao = (
            (exames_mes - exames_mes_anterior)
            / exames_mes_anterior
        ) * 100
    else:
        variacao = 0

    return render(
        request,
        'index.html',
        {
            'pacientes_agendados': pacientes_agendados,
            'resultados_pendentes': resultados_pendentes,
            'exames_pendentes': exames_pendentes,

            'exames_mes': exames_mes,
            'variacao': variacao,
        }
    )


@login_required
@has_permission_decorator('cadastrar_usuario')
def cadastrar_usuario(request):
    if request.method == 'POST':
        form = UsuarioForm(request.POST)
        if form.is_valid():
            user = form.save()
            perfil = form.cleaned_data['perfil']
            ROLES = {
            'Administrador': Administrador,
            'Farmaceutico': Farmaceutico,
            'Recepcionista': Recepcionista,
            'Tecnicolaboratorial': TecnicoLaboratorial}
            role = ROLES[perfil]
            assign_role(user, role)
            if form.is_valid():
                messages.success(request, 'Usuário cadastrado com sucesso!')
            else:
                messages.error(request, 'Ocorreu um erro')

            return redirect('cadastrar_usuario')
        
    else:
        form = UsuarioForm()
    return render(request, 'cadastrar_usuario.html', {'form': form})

@login_required
@has_permission_decorator('cadastrar_paciente')
def cadastrar_paciente(request):
    senha_gerada = None
    if request.method == 'POST':
        form = PacienteForm(request.POST)
        if form.is_valid():
            paciente = form.save()
            senha_gerada = paciente.senha_gerada
            messages.success(request, 'Paciente cadastrado com sucesso!')
            if paciente.email:
                try:
                    send_mail(
                        'Seus dados de acesso - Sistema Odisseu 🐍',

                        f'Olá {paciente.nome},\n\n'
                        f'Sua conta foi criada no Sistema Laboratorial Odisseu.\n\n'
                        f'CPF de acesso: {paciente.cpf}\n'
                        f'Senha de acesso: {senha_gerada}\n\n'
                        f'Utilize esta senha para entrar no sistema '
                        f'e acessar seus exames.\n\n'
                        f'Caso esta senha de acesso seja perdida, '
                        f'recomendamos que você solicite uma nova senha '
                        f'aos responsáveis.\n\n'
                        f'Desejamos um bom uso do sistema.\n\n'
                        f'Atenciosamente,\n'
                        f'Equipe Odisseu. 🐍🧪',

                        None,  # DEFAULT_FROM_EMAIL

                        [paciente.email],
                    )
                    messages.info(request, 'E-mail com os dados de acesso foi enviado ao paciente.')
                except BadHeaderError:
                    messages.warning(request, 'Paciente cadastrado, mas houve um problema no e-mail (cabeçalho inválido).')
                except Exception:
                    logger.exception('Falha ao enviar e-mail de boas-vindas para paciente %s', paciente.pk)
                    messages.warning(request, 'Paciente cadastrado, mas não foi possível enviar o e-mail com a senha.')
            else:
                messages.warning(request, 'Paciente cadastrado sem e-mail informado — a senha não pôde ser enviada por e-mail.')

            form = PacienteForm()
            
    
    else:
        form = PacienteForm()

    context = {
        'form': form,
        'senha_gerada': senha_gerada,
    }
    return render(request, 'cadastrar_paciente.html', context)

@login_required
@has_permission_decorator('agendar_exame')
def agendar_exame(request):

    if request.method == 'POST':

        form = AgendamentoForm(request.POST)

        if form.is_valid():

            paciente = form.cleaned_data['paciente']
            exames = form.cleaned_data['exames']
            data = form.cleaned_data['data']
            solicitante = form.cleaned_data['solicitante']
            for exame in exames:

                Agendamento.objects.create(
                    paciente=paciente,
                    exame=exame,
                    data=data,
                    solicitante=solicitante
                )
            messages.success(request, 'Exame agendado com sucesso!')

            return redirect('agendar_exame')

        else:
            messages.error(request, 'Ocorreu um erro')

    else:
        form = AgendamentoForm()

    return render(
        request,
        'agendar_exame.html',
        {
            'form': form,
        }
    )

@login_required
@has_permission_decorator('exibir_rotina')
def rotina(request):
    data_str = request.GET.get('data')

    if data_str:
        try:
            data = datetime.strptime(data_str, '%Y-%m-%d').date()
        except ValueError:
            messages.error(request, 'Data inválida, exibindo rotina de hoje.')
            data = date.today()

    else:

        data = date.today()

    pacientes = Paciente.objects.filter(agendamento__data=data).distinct().order_by('nome')
    paginator = Paginator(pacientes, 5)
    page_obj = paginator.get_page(request.GET.get('page'))

    page_obj.object_list = Agendamento.objects.filter(
        data=data,
        paciente__in=page_obj.object_list
    ).select_related('paciente').order_by('paciente__nome', 'paciente_id', 'id')


    datas_com_exames = (
        Agendamento.objects
        .filter(data__gte=timezone.localdate())
        .dates('data', 'day')
    )

    return render(request, 'rotina.html', {
        'data': data,
        'page_obj': page_obj,
        'data_exames': datas_com_exames
    })
   
@login_required
@has_permission_decorator('visualizar_resultados')
def resultados(request):
    busca = request.GET.get('busca', '').strip()

    agendamentos = Agendamento.objects.filter(
        resultado__isnull=True
    ).select_related('paciente').order_by(
        'paciente__nome',
        'data'
    )

    if busca:
        agendamentos = agendamentos.filter(
            Q(paciente__nome__icontains=busca) |
            Q(paciente__cpf__icontains=busca) |
            Q(paciente__cns__icontains=busca)
        )

    agrupado = {}

    for agendamento in agendamentos:
        paciente_id = agendamento.paciente_id

        if paciente_id not in agrupado:
            agrupado[paciente_id] = {
                'paciente': agendamento.paciente,
                'agendamentos': []
            }

        agrupado[paciente_id]['agendamentos'].append(agendamento)

    grupos = list(agrupado.values())

    paginator = Paginator(grupos, 5)
    pag_number = request.GET.get('page')
    page_obj = paginator.get_page(pag_number)

    return render(
        request,
        'resultados.html',
         {'busca': busca, 
         'page_obj': page_obj}
    )

@login_required
@has_permission_decorator('digitar_resultados')
def digitar_resultados(request, agendamento_id):
    agendamento = get_object_or_404(Agendamento, id=agendamento_id)

    if hasattr(agendamento, 'resultado'):
        return redirect(
            'editar_resultado',
            resultado_id=agendamento.resultado.id
        )

    exame = EXAMES[agendamento.exame]
    parametros = parametros_do_exame(exame)

    if request.method == 'POST':
        form = ResultadoForm(request.POST)

        campos_vazios = []

        for parametro in parametros:
            valor = request.POST.get(parametro['nome'], '').strip()

            if not valor:
                campos_vazios.append(parametro['nome'])

        if campos_vazios:
            for campo in campos_vazios:
                messages.error(
                    request,
                    f'O campo "{campo}" não pode ficar em branco.'
                )

            return render(
                request,
                'digitar_resultados.html',
                {
                    'form': form,
                    'agendamento': agendamento,
                    'exame': exame,
                }
            )

        if form.is_valid():
            resultado = form.save(commit=False)
            resultado.agendamento = agendamento
            resultado.save()

            for parametro in parametros:
                valor = request.POST.get(
                    parametro['nome'], ''
                ).strip()

                if parametro.get('tipo') == 'diferencial':
                    ResultadoParametro.objects.create(
                        resultado=resultado,
                        nome=parametro['nome'],
                        percentual=valor,
                        valor='',
                        unidade=parametro['unidade'],
                        referencia=parametro['referencia'],
                    )
                else:
                    ResultadoParametro.objects.create(
                        resultado=resultado,
                        nome=parametro['nome'],
                        valor=valor,
                        unidade=parametro['unidade'],
                        referencia=parametro['referencia'],
                    )

            messages.success(
                request,
                'Resultado salvo com sucesso!'
            )
        else:
            messages.error(
                request,
                'Verifique os dados do formulário.'
            )

        return redirect(
            'resultados'
        )

    form = ResultadoForm()

    return render(
        request,
        'digitar_resultados.html',
        {
            'form': form,
            'agendamento': agendamento,
            'exame': exame,
        }
    )

from rolepermissions.checkers import has_permission


def ver_resultados(request, paciente_id, data):

    paciente_sessao = request.session.get('paciente_id')

    if paciente_sessao:
        #nao mexe pra o paciente nao ir pra outro resultado pela url
        if int(paciente_sessao) != int(paciente_id):
            return redirect('paciente_login')
    else:
        if not request.user.is_authenticated:
            return redirect('login')  
        if not has_permission(request.user, 'ver_resultados'):
            return redirect('index')  

    paciente = Paciente.objects.get(id=paciente_id)
    data = datetime.strptime(data, '%Y-%m-%d').date()

    resultados = Resultado.objects.filter(
        agendamento__paciente=paciente,
        agendamento__data=data,
    )

    if paciente_sessao or not has_permission(request.user, 'liberar_resultado'):
        resultados = resultados.filter(liberado=True)
    for resultado in resultados:
        codigo_exame = resultado.agendamento.exame
        exame = EXAMES[codigo_exame]
        resultado.agendamento.amostra = exame.get('amostra', '')
        resultado.agendamento.metodo = exame.get('metodo', '')

    return render(
        request,
        'ver_resultados.html',
        {
            'paciente': paciente,
            'resultados': resultados,
            'data': data,
        }
    )

@login_required
@has_permission_decorator('visualizar_pacientes')
def pacientes(request):
    busca = request.GET.get('busca', '').strip()

    pacientes = Paciente.objects.all()

    if busca:
        pacientes = pacientes.filter(
            Q(nome__icontains=busca) |
            Q(cpf__icontains=busca) |
            Q(cns__icontains=busca)
        )

    paginator = Paginator(pacientes, 5)

    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    for paciente in page_obj:
        paciente.form_editar = PacienteForm(instance=paciente)

    return render(
        request,
        'pacientes.html',
        {
            'page_obj': page_obj,
            'busca': busca,
        }
    )

@login_required
@has_permission_decorator('editar_paciente')
def editar_paciente(request, paciente_id):
    paciente = get_object_or_404(Paciente, id=paciente_id)
    busca = request.POST.get('busca', '')
    page = request.POST.get('page', '')

    url_redirect = reverse('pacientes')
    params = {}
    if busca:
        params['busca'] = busca
    if page:
        params['page'] = page
    if params:
        url_redirect += '?' + urlencode(params)

    if request.method == 'POST':

        if 'gerar_senha' in request.POST:
            senha_texto = paciente.gerar_senha()
            paciente.save()

            messages.success(
                request,
                f'Nova senha gerada para {paciente.nome}: {senha_texto}'
            )

            if paciente.email:
                try:
                    send_mail(
                        'Nova senha de acesso - Sistema Odisseu 🐍',
                        f'Olá {paciente.nome},\n\n'
                        f'Informamos que sua senha de acesso ao sistema foi redefinida.\n\n'
                        f'Nova senha: {senha_texto}\n\n'
                        f'Utilize esta senha para acessar seus exames.\n'
                        f'Atenciosamente, \n     Equipe Odisseu.🐍🧪 ',
                        None,
                        [paciente.email],
                    )
                    messages.success(request, f'Nova senha gerada e enviada por e-mail para {paciente.nome}.')
                except Exception:
                    logger.exception('Falha ao enviar e-mail de nova senha para paciente %s', paciente.pk)
                    messages.warning(request, f'Nova senha gerada para {paciente.nome}: {senha_texto} (falha ao enviar e-mail)')
            else:
                messages.success(request, f'Nova senha gerada para {paciente.nome}: {senha_texto}')
                return redirect('pacientes')

        form = PacienteForm(
            request.POST,
            instance=paciente
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Paciente editado com sucesso!'
            )

        else:
            messages.error(
                request,
                'Ocorreu um erro ao editar o paciente.'
            )

    return redirect('pacientes')

@login_required
@has_permission_decorator('editar_resultado')
def editar_resultado(request, resultado_id):
    resultado = Resultado.objects.get(id=resultado_id)
    agendamento = resultado.agendamento
    parametros = resultado.parametros.all()

    if request.method == 'POST':
        for parametro in parametros:
            if parametro.percentual != '' or parametro.nome in [
                'Neutrófilos', 'Linfócitos', 'Monócitos', 'Eosinófilos', 'Basófilos'
            ]:
                parametro.percentual = request.POST.get(f'parametro_{parametro.id}', '')
            else:
                parametro.valor = request.POST.get(f'parametro_{parametro.id}', '')
            parametro.save()

        resultado.observacao = request.POST.get('observacao', '')
        resultado.save()
        messages.success(request, 'Resultado editado com sucesso!')

        return redirect(f'/rotina?data={agendamento.data.strftime("%Y-%m-%d")}')

    return render(request, 'editar_resultado.html', {
        'resultado': resultado, 'agendamento': agendamento, 'parametros': parametros,
    })


def rotina_impressao(request):

    data_str = request.GET.get('data')

    if data_str:

        data = datetime.strptime(
            data_str,
            '%Y-%m-%d'
        ).date()

    else:

        data = date.today()


    agendamentos = Agendamento.objects.filter(
        data=data
    ).select_related(
        'paciente'
    ).order_by(
        'paciente__nome'
    )


    exames_impressao = []


    for agendamento in agendamentos:

        exame = EXAMES.get(
            agendamento.exame
        )

        if not exame:
            continue


        exames_impressao.append({
            'agendamento': agendamento,
            'exame': exame,
        })


    return render(
        request,
        'rotina_impressao.html',
        {
            'data': data,
            'exames_impressao': exames_impressao,
        }
    )
@login_required
@has_permission_decorator('liberar_resultados')
def liberar_resultados(request):

    if request.method == 'POST':

        linhas_afetadas=ids_selecionados = request.POST.getlist('resultados')

        if ids_selecionados: 
                linhas_afetadas = Resultado.objects.filter(
                    id__in=ids_selecionados
                ).update(liberado=True)

                if linhas_afetadas > 0:
                    messages.success(request, f'{linhas_afetadas} resultado(s) liberado(s) com sucesso!')
                else:
                    messages.warning(request, 'Os resultados selecionados já estavam liberados ou não foram encontrados.')
        else:
            messages.error(request, 'Nenhum resultado foi selecionado para liberação.')

        return redirect('liberar_resultados')

    resultados_pendentes = Resultado.objects.filter(
        liberado=False
    ).select_related(
        'agendamento__paciente'
    ).order_by(
        'agendamento__paciente__nome',
        'agendamento__data'
    )

    busca = request.GET.get('busca', '').strip()
    if busca:
        resultados_pendentes = resultados_pendentes.filter(
        agendamento__paciente__nome__icontains=busca
    )
    agrupado = {}
    for resultado in resultados_pendentes:
        chave = (resultado.agendamento.paciente_id, resultado.agendamento.data)
        if chave not in agrupado:
            agrupado[chave] = {
                'paciente': resultado.agendamento.paciente,
                'data': resultado.agendamento.data,
                'resultados': [],
            }
        agrupado[chave]['resultados'].append(resultado)
    grupos = list(agrupado.values())

    paginator = Paginator(grupos, 5)
    
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(
        request,
        'liberar_resultados.html',
        {'busca': busca, 'page_obj': page_obj}

    )
@login_required
@has_permission_decorator('excluir_agendamento')
def excluir_agendamento(request, agendamento_id):
    agendamento = get_object_or_404(Agendamento, id=agendamento_id)

    paciente = agendamento.paciente
    data = agendamento.data

    agendamentos = Agendamento.objects.filter(
        paciente=paciente,
        data=data
    )

    for item in agendamentos:
        resultado = Resultado.objects.filter(
            agendamento=item,
            liberado=True
        ).exists()

        if not resultado:
            item.delete()

    messages.success(
        request,
        'Agendamentos sem resultados liberados excluídos com sucesso!'
    )

    return redirect(
        f'/rotina?data={data.strftime("%Y-%m-%d")}'
    )

#usuario
@login_required
@has_permission_decorator('visualizar_usuarios')
def usuarios(request):
    busca = request.GET.get('busca', '').strip()
    usuarios = User.objects.all().order_by('first_name', 'last_name', 'id')


    if busca:
        usuarios = usuarios.filter(
            Q(first_name__icontains=busca) |
            Q(last_name__icontains=busca) |
            Q(username__icontains=busca) |
            Q(email__icontains=busca)
        )

    for usuario in usuarios:
        if has_role(usuario, Administrador):
            usuario.perfil = 'Administrador'
        elif has_role(usuario, Farmaceutico):
            usuario.perfil = 'Farmacêutico'
        elif has_role(usuario, Recepcionista):
            usuario.perfil = 'Recepcionista'
        elif has_role(usuario, TecnicoLaboratorial):
            usuario.perfil = 'Técnico Laboratorial'

    paginator = Paginator(usuarios, 5)

    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(
        request,
        'usuarios.html',
        {
            'busca': busca,
            'page_obj': page_obj
        }
    )

def inativar_usuario(request, id):

    if request.method == 'POST':

        usuario = get_object_or_404(User, id=id)

        if request.user.id == usuario.id:

            if has_role(request.user, Administrador):
                administradores_ativos = 0

                for user in User.objects.filter(is_active=True):
                    if has_role(user, Administrador):
                        administradores_ativos += 1

                if administradores_ativos == 1:
                    messages.error(
                        request,
                        'Você não pode inativar sua própria conta, pois é o único administrador ativo do sistema.'
                    )
                    return redirect('usuarios')

        usuario.is_active = False
        usuario.save()
        messages.success(request, "Usuário inativado com sucesso!")
    return redirect('usuarios')

def ativar_usuario(request, id):

  if request.method == 'POST':

    usuario = get_object_or_404(User, id=id)

    usuario.is_active = True
    usuario.save()
    messages.success(request, "Usuário ativado com sucesso!")
    return redirect('usuarios')


def editar_usuarios(request, id):
    usuario = get_object_or_404(User, id=id)
    busca = request.GET.get('busca', '').strip()
    page = request.GET.get('page', '')

    url_redirect = reverse('usuarios')
    params = {}
    if busca:
        params['busca'] = busca
    if page:
        params['page'] = page
    if params:
        url_redirect += '?' + urlencode(params)
    if request.method == 'POST':
        form = UsuarioEdicaoForm(request.POST, instance=usuario)
        if form.is_valid():
            form.save()
            messages.success(request, "Usuário editado com sucesso!")
            return redirect(url_redirect)
        else:
            messages.error(request, "Ocorreu um erro ao editar o usuário")
            form_edicao = form  
    else:
        form_edicao = UsuarioEdicaoForm(instance=usuario)

    usuarios = User.objects.all().order_by('first_name', 'last_name', 'id')

    if busca:
        usuarios = usuarios.filter(
            Q(first_name__icontains=busca) |
            Q(last_name__icontains=busca) |
            Q(username__icontains=busca) |
            Q(email__icontains=busca)
        )

    for usuario_item in usuarios:
        if has_role(usuario_item, Administrador):
            usuario_item.perfil = 'Administrador'
        elif has_role(usuario_item, Farmaceutico):
            usuario_item.perfil = 'Farmacêutico'
        elif has_role(usuario_item, Recepcionista):
            usuario_item.perfil = 'Recepcionista'
        elif has_role(usuario_item, TecnicoLaboratorial):
            usuario_item.perfil = 'Técnico Laboratorial'

    paginator = Paginator(usuarios, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'usuarios.html', {
        'page_obj': page_obj,
        'usuario_edicao': usuario,
        'form_edicao': form_edicao,
        'busca': busca,
    })

def paciente_login(request):
    if request.method == 'POST':
        cpf = request.POST.get('cpf', '').strip()
        senha = request.POST.get('senha', '').strip()

        paciente = Paciente.objects.filter(cpf=cpf).first()

        if paciente and paciente.check_senha(senha):
            request.session['paciente_id'] = paciente.id
            return redirect('paciente_historico')
        else:
            messages.error(request, 'CPF ou senha inválidos.')

    return render(request, 'paciente_login.html')


def paciente_historico(request):
    paciente_id = request.session['paciente_id']
    paciente = get_object_or_404(Paciente, id=paciente_id)

    historico = paciente.historico_agendamentos()

    data_str = request.GET.get('data')

    if data_str:
        try:
            data = datetime.strptime(data_str, '%Y-%m-%d').date()
        except ValueError:
            messages.error(request, 'Data inválida.')
            data = None

        if data:
            historico = [
                grupo for grupo in historico
                if grupo['data'] == data
            ]

    return render(request, 'paciente_historico.html', {
        'paciente': paciente,
        'historico': historico,
        'data_filtro': data if data_str and data else None,
    })
def paciente_logout(request):
    request.session.pop('paciente_id', None)


    return redirect('paciente_login')  

MAX_DIAS_RELATORIO = 92  # período máximo do relatório, em dias

STATUS_RESULTADO = {
    'liberado': 'Resultado liberado',
    'aguardando': 'Aguardando liberação',
    'pendente': 'Resultado pendente',
}


def _periodo_relatorio(request):
    """Retorna (data_inicio, data_fim, erro). Sem filtro enviado: (None, None, None)."""
    inicio_str = request.GET.get('data_inicio')
    fim_str = request.GET.get('data_fim')

    if not inicio_str and not fim_str:
        return None, None, None

    try:
        data_inicio = datetime.strptime(inicio_str, '%Y-%m-%d').date()
        data_fim = datetime.strptime(fim_str, '%Y-%m-%d').date()
    except (TypeError, ValueError):
        return None, None, 'Informe datas válidas para gerar o relatório.'

    if data_inicio > data_fim:
        return None, None, 'A data inicial não pode ser maior que a data final.'

    if (data_fim - data_inicio).days > MAX_DIAS_RELATORIO:
        return None, None, f'O período máximo do relatório é de {MAX_DIAS_RELATORIO} dias.'

    return data_inicio, data_fim, None


def _agendamentos_periodo(data_inicio, data_fim):
    return (
        Agendamento.objects
        .filter(data__range=(data_inicio, data_fim))
        .select_related('paciente', 'resultado')
        .order_by('data', 'paciente__nome', 'id')
    )


def _status_resultado(agendamento):
    resultado = getattr(agendamento, 'resultado', None)
    if resultado is None:
        return 'pendente'
    return 'liberado' if resultado.liberado else 'aguardando'


@login_required
@has_permission_decorator('gerar_relatorios')
def relatorios(request):
    data_inicio, data_fim, erro = _periodo_relatorio(request)
    if erro:
        messages.error(request, erro)

    hoje = timezone.localdate()

    inicio_mes = hoje.replace(day=1)
    inicio_proximo_mes = (inicio_mes + timedelta(days=32)).replace(day=1)

    agendamentos_mes = Agendamento.objects.filter(
        data__gte=inicio_mes,
        data__lt=inicio_proximo_mes
    )

    total_agendamentos = agendamentos_mes.count()

    pacientes_cadastrados = Paciente.objects.count()

    resultados_digitados = agendamentos_mes.filter(
        resultado__isnull=False
    ).count()

    aguardando_liberacao = agendamentos_mes.filter(
        resultado__isnull=False,
        resultado__liberado=False
    ).count()

    pendentes = agendamentos_mes.filter(
        resultado__isnull=True
    ).count()

    liberados = agendamentos_mes.filter(
        resultado__liberado=True
    ).count()

    status_grafico = [
        {
            'nome': 'Aguardando digitação',
            'total': pendentes,
            'classe': 'status-pendente',
        },
        {
            'nome': 'Aguardando liberação',
            'total': aguardando_liberacao,
            'classe': 'status-aguardando',
        },
        {
            'nome': 'Liberados',
            'total': liberados,
            'classe': 'status-liberado',
        },
    ]

    for status in status_grafico:
        status['percentual'] = (
            round(status['total'] / total_agendamentos * 100)
            if total_agendamentos else 0
        )

    inicio_grafico = inicio_mes

    for _ in range(5):
        inicio_grafico = (
            inicio_grafico - timedelta(days=1)
        ).replace(day=1)

    dados_meses = Agendamento.objects.filter(
        data__gte=inicio_grafico,
        data__lt=inicio_proximo_mes
    ).values(
        'data__year',
        'data__month'
    ).annotate(
        total=Count('id')
    ).order_by(
        'data__year',
        'data__month'
    )

    totais_meses = {
        (item['data__year'], item['data__month']): item['total']
        for item in dados_meses
    }

    nomes_meses = [
        'Jan', 'Fev', 'Mar', 'Abr', 'Mai', 'Jun',
        'Jul', 'Ago', 'Set', 'Out', 'Nov', 'Dez'
    ]

    meses_grafico = []
    mes_atual = inicio_grafico

    for _ in range(6):
        total = totais_meses.get(
            (mes_atual.year, mes_atual.month), 0
        )

        meses_grafico.append({
            'nome': nomes_meses[mes_atual.month - 1],
            'total': total,
        })

        mes_atual = (
            mes_atual + timedelta(days=32)
        ).replace(day=1)

    maior_total = max(
        (mes['total'] for mes in meses_grafico),
        default=0
    )

    for mes in meses_grafico:
        mes['altura'] = (
            round(mes['total'] / maior_total * 100)
            if maior_total else 0
        )

    dias = []
    resumo = None

    if data_inicio and data_fim:
        agrupado = {}
        pacientes_ids = set()
        por_status = {codigo: 0 for codigo in STATUS_RESULTADO}
        total = 0

        for ag in _agendamentos_periodo(data_inicio, data_fim):
            ag.status = _status_resultado(ag)
            ag.status_texto = STATUS_RESULTADO[ag.status]

            dia = agrupado.setdefault(ag.data, {})
            grupo = dia.setdefault(
                ag.paciente_id,
                {'paciente': ag.paciente, 'agendamentos': []},
            )

            grupo['agendamentos'].append(ag)
            pacientes_ids.add(ag.paciente_id)
            por_status[ag.status] += 1
            total += 1

        dias = [
            {'data': data, 'pacientes': list(pacientes.values())}
            for data, pacientes in agrupado.items()
        ]

        resumo = {
            'total_agendamentos': total,
            'total_pacientes': len(pacientes_ids),
            'liberados': por_status['liberado'],
            'aguardando': por_status['aguardando'],
            'pendentes': por_status['pendente'],
        }

    hoje_form = hoje.isoformat()

    return render(request, 'relatorios.html', {
        'data_inicio': data_inicio,
        'data_fim': data_fim,
        'inicio_form': request.GET.get('data_inicio') or hoje_form,
        'fim_form': request.GET.get('data_fim') or hoje_form,
        'gerado': bool(data_inicio and data_fim),
        'dias': dias,
        'resumo': resumo,

        'pacientes_cadastrados': pacientes_cadastrados,
        'total_agendamentos': total_agendamentos,
        'resultados_digitados': resultados_digitados,
        'aguardando_liberacao': aguardando_liberacao,

        'meses_grafico': meses_grafico,
        'status_grafico': status_grafico,
    })


    # if data_inicio and data_fim:
    #     agrupado = {}
    #     pacientes_ids = set()
    #     por_status = {codigo: 0 for codigo in STATUS_RESULTADO}
    #     total = 0

    #     for ag in _agendamentos_periodo(data_inicio, data_fim):
    #         ag.status = _status_resultado(ag)
    #         ag.status_texto = STATUS_RESULTADO[ag.status]

    #         dia = agrupado.setdefault(ag.data, {})
    #         grupo = dia.setdefault(
    #             ag.paciente_id,
    #             {'paciente': ag.paciente, 'agendamentos': []},
    #         )
    #         grupo['agendamentos'].append(ag)

    #         pacientes_ids.add(ag.paciente_id)
    #         por_status[ag.status] += 1
    #         total += 1

    #     dias = [
    #         {'data': data, 'pacientes': list(pacientes.values())}
    #         for data, pacientes in agrupado.items()
    #     ]
    #     resumo = {
    #         'total_agendamentos': total,
    #         'total_pacientes': len(pacientes_ids),
    #         'liberados': por_status['liberado'],
    #         'aguardando': por_status['aguardando'],
    #         'pendentes': por_status['pendente'],
    #     }

    # hoje = date.today().isoformat()

    # return render(request, 'relatorios.html', {
    #     'data_inicio': data_inicio,
    #     'data_fim': data_fim,
    #     'inicio_form': request.GET.get('data_inicio') or hoje,
    #     'fim_form': request.GET.get('data_fim') or hoje,
    #     'gerado': bool(data_inicio and data_fim),
    #     'dias': dias,
    #     'resumo': resumo,
    # })


@login_required
@has_permission_decorator('gerar_relatorios')
def relatorios_exportar(request):
    data_inicio, data_fim, erro = _periodo_relatorio(request)

    if erro or not (data_inicio and data_fim):
        messages.error(request, erro or 'Informe o período para exportar o relatório.')
        return redirect('relatorios')

    response = HttpResponse(content_type='text/csv; charset=utf-8')
    response['Content-Disposition'] = (
        f'attachment; filename="relatorio_{data_inicio:%Y%m%d}_{data_fim:%Y%m%d}.csv"'
    )
    response.write('\ufeff')  # BOM: o Excel reconhece os acentos

    writer = csv.writer(response, delimiter=';')  # separador esperado pelo Excel em pt-BR
    writer.writerow(['Data', 'Paciente', 'Exame', 'Situação do resultado'])

    for ag in _agendamentos_periodo(data_inicio, data_fim):
        writer.writerow([
            ag.data.strftime('%d/%m/%Y'),
            ag.paciente.nome,
            ag.get_exame_display(),
            STATUS_RESULTADO[_status_resultado(ag)],
        ])

    return response
def ajuda(request):
    return render(request, 'ajuda.html')
def config(request):
    if has_role(request.user, Administrador):
        perfil = 'Administrador'

    elif has_role(request.user, Farmaceutico):
        perfil = 'Farmacêutico'

    elif has_role(request.user, Recepcionista):
        perfil = 'Recepcionista'

    elif has_role(request.user, TecnicoLaboratorial):
        perfil = 'Técnico Laboratorial'

    else:
        perfil = 'Sem perfil'

    usuarios = User.objects.all().order_by('first_name', 'last_name', 'id')

    return render(request, 'configuracao.html', {
        'perfil': perfil,
        'usuarios': usuarios
    })
from django.shortcuts import redirect
from django.contrib import messages
from .models import PerfilUsuario

def atualizar_avatar(request):

    if request.method == 'POST':

        avatar = request.POST.get('avatar')

        avatares_permitidos = [
            'avatar1.png',
            'avatar2.png',
            'avatar3.png',
            'avatar4.png',
            'avatar5.png',
            'avatar6.png',
        ]

        if avatar not in avatares_permitidos:
            messages.error(request, 'Avatar inválido.')
            return redirect('config')

        perfil, criado = PerfilUsuario.objects.get_or_create(
            usuario=request.user
        )

        perfil.avatar = avatar
        perfil.save()

        messages.success(request, 'Avatar atualizado com sucesso!')

    return redirect('config')
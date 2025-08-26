#!/usr/bin/env python3
"""
Script de teste interativo para a API CV Master
Este script coleta informações do usuário via terminal e testa o fluxo completo:
1. Coleta dados do perfil interativamente
2. Envio do perfil do usuário
3. Geração de currículo personalizado em PDF
"""

import requests
import json
import sys

# Configurações da API
BASE_URL = "http://127.0.0.1:8000"
OUTPUT_PDF_FILE = "curriculo_gerado.pdf"

def get_user_input(prompt, required=True):
    """Solicita entrada do usuário com validação."""
    while True:
        value = input(prompt).strip()
        if value or not required:
            return value
        print("❌ Este campo é obrigatório. Por favor, insira um valor.")

def get_list_input(prompt, min_items=1):
    """Solicita uma lista de itens do usuário."""
    print(prompt)
    print("(Digite os itens um por linha. Digite 'fim' para finalizar)")
    items = []
    while True:
        item = input(f"  {len(items)+1}. ").strip()
        if item.lower() == 'fim':
            break
        if item:
            items.append(item)
    
    if len(items) < min_items:
        print(f"❌ Você precisa inserir pelo menos {min_items} item(s).")
        return get_list_input(prompt, min_items)
    
    return items

def collect_education_data():
    """Coleta dados de educação do usuário."""
    print("\n📚 INFORMAÇÕES EDUCACIONAIS")
    print("Quantas formações você deseja adicionar?")
    
    try:
        num_education = int(input("Número de formações: "))
    except ValueError:
        print("❌ Por favor, digite um número válido.")
        return collect_education_data()
    
    education_list = []
    for i in range(num_education):
        print(f"\n--- Formação {i+1} ---")
        education = {
            "institution": get_user_input("Instituição: "),
            "degree": get_user_input("Curso/Diploma: "),
            "start_date": get_user_input("Data de início (ex: 2018-02): "),
            "end_date": get_user_input("Data de fim (ex: 2022-12): ")
        }
        education_list.append(education)
    
    return education_list

def collect_experience_data():
    """Coleta dados de experiência profissional do usuário."""
    print("\n💼 EXPERIÊNCIA PROFISSIONAL")
    print("Quantas experiências você deseja adicionar?")
    
    try:
        num_experiences = int(input("Número de experiências: "))
    except ValueError:
        print("❌ Por favor, digite um número válido.")
        return collect_experience_data()
    
    experience_list = []
    for i in range(num_experiences):
        print(f"\n--- Experiência {i+1} ---")
        company = get_user_input("Empresa: ")
        position = get_user_input("Cargo: ")
        start_date = get_user_input("Data de início (ex: 2020-01): ")
        end_date = get_user_input("Data de fim (ex: 2023-12): ")
        
        print("Descreva suas principais atividades e conquistas:")
        description = get_list_input("Atividades/conquistas:", min_items=1)
        
        experience = {
            "company": company,
            "position": position,
            "start_date": start_date,
            "end_date": end_date,
            "description": description
        }
        experience_list.append(experience)
    
    return experience_list

def collect_profile_data():
    """Coleta todos os dados do perfil do usuário interativamente."""
    print("🚀 Bem-vindo ao teste da API CV Master!")
    print("=" * 50)
    print("Vamos coletar suas informações para criar seu perfil.\n")
    
    # Informações pessoais
    print("👤 INFORMAÇÕES PESSOAIS")
    user_id = get_user_input("ID do usuário (ex: user_123): ")
    full_name = get_user_input("Nome completo: ")
    email = get_user_input("E-mail: ")
    phone = get_user_input("Telefone: ")
    linkedin = get_user_input("LinkedIn URL (opcional): ", required=False)
    github = get_user_input("GitHub URL (opcional): ", required=False)
    
    # Resumo profissional
    print("\n📝 RESUMO PROFISSIONAL")
    summary = get_user_input("Descreva seu perfil profissional: ")
    
    # Habilidades
    print("\n🛠️  HABILIDADES")
    skills = get_list_input("Liste suas habilidades técnicas:", min_items=3)
    
    # Educação
    education = collect_education_data()
    
    # Experiência
    experience = collect_experience_data()
    
    # Montar o perfil
    profile_data = {
        "full_name": full_name,
        "email": email,
        "phone_number": phone,
        "professional_summary": summary,
        "skills": skills,
        "education": education,
        "experience": experience
    }
    
    # Adicionar URLs opcionais se fornecidas
    if linkedin:
        profile_data["linkedin_url"] = linkedin
    if github:
        profile_data["github_url"] = github
    
    return user_id, profile_data

def send_profile(user_id, profile_data):
    """Envia o perfil do usuário para a API."""
    print(f"\n📤 Enviando perfil para o usuário '{user_id}'...")
    
    try:
        url = f"{BASE_URL}/profile/{user_id}"
        response = requests.post(url, json=profile_data, timeout=10)
        
        if response.status_code == 200:
            print("✅ Perfil enviado com sucesso!")
            return True
        else:
            print(f"❌ Erro ao enviar perfil. Status: {response.status_code}")
            print(f"   Resposta: {response.text}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ Erro: Não foi possível conectar à API!")
        print("   Certifique-se de que o servidor está rodando em http://127.0.0.1:8000")
        return False
    except requests.exceptions.Timeout:
        print("❌ Erro: Timeout na requisição!")
        return False
    except Exception as e:
        print(f"❌ Erro inesperado: {e}")
        return False

def get_job_description():
    """Solicita ao usuário que insira a descrição da vaga."""
    print("\n📝 DESCRIÇÃO DA VAGA")
    print("Agora vamos gerar o currículo personalizado!")
    print("Cole ou digite a descrição da vaga de emprego:")
    print("-" * 50)
    
    lines = []
    print("(Pressione Enter duas vezes para finalizar)")
    
    empty_lines = 0
    while True:
        try:
            line = input()
            if not line.strip():
                empty_lines += 1
                if empty_lines >= 2:
                    break
            else:
                empty_lines = 0
                
            lines.append(line)
        except KeyboardInterrupt:
            print("\n❌ Operação cancelada pelo usuário.")
            sys.exit(0)
    
    job_description = '\n'.join(lines).strip()
    
    if not job_description:
        print("⚠️  Nenhuma descrição inserida.")
        retry = input("Deseja tentar novamente? (s/n): ")
        if retry.lower() == 's':
            return get_job_description()
        else:
            print("❌ Teste cancelado.")
            sys.exit(0)
    
    return job_description

def generate_resume(user_id, job_description):
    """Gera o currículo personalizado."""
    print(f"\n🤖 Gerando currículo personalizado...")
    
    # Escolha da estratégia
    print("\nEscolha a estratégia de geração:")
    print("1. Honesta (honest)")
    print("2. Estratégica/Upskilling (strategic-upskilling)")
    
    while True:
        choice = input("Digite 1 ou 2: ").strip()
        if choice == "1":
            strategy = "honest"
            break
        elif choice == "2":
            strategy = "strategic-upskilling"
            break
        else:
            print("❌ Opção inválida. Digite 1 ou 2.")
    
    # Opção Google Drive
    save_to_drive = input("\nDeseja salvar no Google Drive? (s/n): ").lower() == 's'
    
    payload = {
        "user_id": user_id,
        "job_description": job_description,
        "strategy": strategy,
        "save_to_drive": save_to_drive
    }
    
    try:
        url = f"{BASE_URL}/resume/generate"
        response = requests.post(url, json=payload, timeout=30)
        
        if response.status_code == 200:
            print("✅ Currículo gerado com sucesso!")
            
            # Salvar o PDF
            with open(OUTPUT_PDF_FILE, 'wb') as pdf_file:
                pdf_file.write(response.content)
            
            print(f"📄 PDF salvo como '{OUTPUT_PDF_FILE}'")
            print(f"   Tamanho: {len(response.content)} bytes")
            return True
        else:
            print(f"❌ Erro ao gerar currículo. Status: {response.status_code}")
            print(f"   Resposta: {response.text}")
            return False
            
    except requests.exceptions.Timeout:
        print("❌ Erro: Timeout na geração do currículo (pode demorar mais que o esperado)")
        return False
    except Exception as e:
        print(f"❌ Erro inesperado: {e}")
        return False

def main():
    """Função principal do script de teste."""
    try:
        # Passo 1: Coletar dados do perfil
        user_id, profile_data = collect_profile_data()
        
        # Mostrar resumo dos dados coletados
        print(f"\n📋 RESUMO DOS DADOS COLETADOS")
        print("=" * 40)
        print(f"Nome: {profile_data['full_name']}")
        print(f"Email: {profile_data['email']}")
        print(f"Habilidades: {len(profile_data['skills'])} itens")
        print(f"Educação: {len(profile_data['education'])} formações")
        print(f"Experiência: {len(profile_data['experience'])} experiências")
        
        # Confirmação
        confirm = input("\nOs dados estão corretos? (s/n): ")
        if confirm.lower() != 's':
            print("❌ Teste cancelado pelo usuário.")
            sys.exit(0)
        
        # Passo 2: Enviar perfil
        if not send_profile(user_id, profile_data):
            print("\n❌ Falha no envio do perfil. Teste interrompido.")
            sys.exit(1)
        
        # Passo 3: Obter descrição da vaga
        job_description = get_job_description()
        print(f"\n📋 Descrição recebida ({len(job_description)} caracteres)")
        
        # Passo 4: Gerar currículo
        if generate_resume(user_id, job_description):
            print("\n🎉 Teste concluído com sucesso!")
            print(f"   Verifique o arquivo '{OUTPUT_PDF_FILE}' no diretório atual.")
        else:
            print("\n❌ Falha na geração do currículo.")
            sys.exit(1)
    
    except KeyboardInterrupt:
        print("\n❌ Teste interrompido pelo usuário.")
        sys.exit(0)

if __name__ == "__main__":
    main()

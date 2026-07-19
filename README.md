# azure-aks-security-baseline

## 🚀 Featured Project
Azure AKS Security Baseline — a cloud-native security showcase project focused on Azure, IAM, Kubernetes hardening, and automation.

这是一个面向求职展示的 Azure 云原生安全综合项目，重点展示：
- 使用 Terraform 在 Azure 上部署 AKS
- 集成 Microsoft Entra ID Workload Identity
- 设计基于角色的 Kubernetes 命名空间访问模型
- 加固 Pod Security Standards、网络策略和 RBAC
- 接入 Azure Monitor 与 Microsoft Defender for Cloud
- 使用 Python 编写安全基线检测脚本

## 项目定位

该项目不走渗透测试/红蓝对抗路线，而是聚焦云原生基础设施安全、身份与访问管理、合规与自动化，这更符合云安全工程师、平台安全工程师和云架构安全岗位的职业方向。

## 设计亮点

1. Azure 身份优先
   - 使用 Entra ID 与 Workload Identity，而非静态密钥
   - 与 IAM / 企业身份管理背景高度契合

2. 最小权限访问模型
   - 用命名空间级别的 Role / RoleBinding 限制访问
   - 避免 cluster-admin 级别的宽泛权限

3. 安全默认值
   - Restricted Pod Security Standards
   - 默认拒绝网络流量
   - 限制特权容器与提权能力

4. 可观测与可审计
   - Azure Monitor 收集 AKS 日志与指标
   - Defender for Cloud 提供安全态势与合规视角

## 项目结构

```text
infra/terraform        Terraform 配置
k8s/base               Kubernetes 安全基线 manifests
scripts                安全基线检测脚本
docs/architecture      架构图与设计说明
docs/modules          模块级文档
.github/workflows     CI 校验流程
```

## 架构图

```mermaid
flowchart LR
    User[Engineer / Admin] --> Entra[Microsoft Entra ID]
    Entra --> AKS[Azure Kubernetes Service]
    AKS --> ACR[Azure Container Registry]
    AKS --> Monitor[Azure Monitor / Log Analytics]
    AKS --> Defender[Microsoft Defender for Cloud]
    AKS --> WI[Workload Identity]
```

## 面试讲解主线

- 为什么 Azure 原生身份比静态 Secret 更适合企业场景
- 为什么命名空间级别 RBAC 比 cluster-admin 更安全
- 如何把安全控制变成 IaC 与自动化检查的一部分

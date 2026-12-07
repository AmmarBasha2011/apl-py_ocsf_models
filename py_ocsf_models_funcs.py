"""مولّد تلقائياً — مكتبة py_ocsf_models لـ APL.

مكتبة py_ocsf_models للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية py_ocsf_models، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PY_OCSF_MODELS_FUNCS = {
    "بي_وكسف_موديلس_وبجيكتس_ابي_API": "py_ocsf_models.objects.api.API",
    "بي_وكسف_موديلس_وبجيكتس_اسيسمينت_اسيسمينت": "py_ocsf_models.objects.assessment.Assessment",
    "بي_وكسف_موديلس_وبجيكتس_افيكتيد_سوفتوار_باكاج_افيكتيد_سوفتوار_باكاج": "py_ocsf_models.objects.affected_software_package.AffectedSoftwarePackage",
    "بي_وكسف_موديلس_وبجيكتس_افيكتيد_سوفتوار_باكاج_سوفتوار_باكاج_نوع_ID": "py_ocsf_models.objects.affected_software_package.SoftwarePackageTypeID",
    "بي_وكسف_موديلس_وبجيكتس_اكاونت_اكاونت": "py_ocsf_models.objects.account.Account",
    "بي_وكسف_موديلس_وبجيكتس_اكاونت_نوع_ID": "py_ocsf_models.objects.account.TypeID",
    "بي_وكسف_موديلس_وبجيكتس_اناليتيك_اناليتيك": "py_ocsf_models.objects.analytic.Analytic",
    "بي_وكسف_موديلس_وبجيكتس_بوليسي_بوليسي": "py_ocsf_models.objects.policy.Policy",
    "بي_وكسف_موديلس_وبجيكتس_تشيك_تشيك": "py_ocsf_models.objects.check.Check",
    "بي_وكسف_موديلس_وبجيكتس_جمّع_جمّع": "py_ocsf_models.objects.group.Group",
    "بي_وكسف_موديلس_وبجيكتس_جيولوكاتيون_جيو_لوكاتيون": "py_ocsf_models.objects.geolocation.GeoLocation",
    "بي_وكسف_موديلس_وبجيكتس_دنس_كويري_DNS_كويري": "py_ocsf_models.objects.dns_query.DNSQuery",
    "بي_وكسف_موديلس_وبجيكتس_دنس_كويري_DNS_وبكود_ID": "py_ocsf_models.objects.dns_query.DNSOpcodeID",
    "بي_وكسف_موديلس_وبجيكتس_ديفيك_ديفيك": "py_ocsf_models.objects.device.Device",
    "بي_وكسف_موديلس_وبجيكتس_ديفيك_ديفيك_نوع": "py_ocsf_models.objects.device.DeviceType",
    "بي_وكسف_موديلس_وبجيكتس_ديفيك_ريسك_ليفيل_ID": "py_ocsf_models.objects.device.RiskLevelID",
    "بي_وكسف_موديلس_وبجيكتس_ديفيك_هاردوار_معلومات_ديسبلي": "py_ocsf_models.objects.device_hardware_info.Display",
    "بي_وكسف_موديلس_وبجيكتس_ديفيك_هاردوار_معلومات_ديفيك_هاردوار_معلومات": "py_ocsf_models.objects.device_hardware_info.DeviceHardwareInfo",
    "بي_وكسف_موديلس_وبجيكتس_ديفيك_هاردوار_معلومات_كيبورد_ينفورماتيون": "py_ocsf_models.objects.device_hardware_info.KeyboardInformation",
    "بي_وكسف_موديلس_وبجيكتس_ريساورك_ديتيلس_ريساورك_ديتيلس": "py_ocsf_models.objects.resource_details.ResourceDetails",
    "بي_وكسف_موديلس_وبجيكتس_ريسبونس_يليمينتس_ريسبونس_يليمينتس": "py_ocsf_models.objects.response_elements.ResponseElements",
    "بي_وكسف_موديلس_وبجيكتس_ريكويست_يليمينتس_ريكويست_يليمينتس": "py_ocsf_models.objects.request_elements.RequestElements",
    "بي_وكسف_موديلس_وبجيكتس_ريلاتيد_يفينت_ريلاتيد_يفينت": "py_ocsf_models.objects.related_event.RelatedEvent",
    "بي_وكسف_موديلس_وبجيكتس_ريميدياتيون_ريميدياتيون": "py_ocsf_models.objects.remediation.Remediation",
    "بي_وكسف_موديلس_وبجيكتس_سيرفيك_سيرفيك": "py_ocsf_models.objects.service.Service",
    "بي_وكسف_موديلس_وبجيكتس_ضرب_ضرب": "py_ocsf_models.objects.product.Product",
    "بي_وكسف_موديلس_وبجيكتس_ضرب_فيتور": "py_ocsf_models.objects.product.Feature",
    "بي_وكسف_موديلس_وبجيكتس_فولنيرابيليتي_ديتيلس_فولنيرابيليتي_ديتيلس": "py_ocsf_models.objects.vulnerability_details.VulnerabilityDetails",
    "بي_وكسف_موديلس_وبجيكتس_فيرديكت_فيرديكت_ID": "py_ocsf_models.objects.verdict.VerdictID",
    "بي_وكسف_موديلس_وبجيكتس_فينجيربرينت_الجوريثم_ID": "py_ocsf_models.objects.fingerprint.AlgorithmID",
    "بي_وكسف_موديلس_وبجيكتس_فينجيربرينت_فينجير_برينت": "py_ocsf_models.objects.fingerprint.FingerPrint",
    "بي_وكسف_موديلس_وبجيكتس_فيندينج_معلومات_فيندينج_ينفورماتيون": "py_ocsf_models.objects.finding_info.FindingInformation",
    "بي_وكسف_موديلس_وبجيكتس_كب_ارتيكل_KB_ارتيكل": "py_ocsf_models.objects.kb_article.KBArticle",
    "بي_وكسف_موديلس_وبجيكتس_كف_CVE": "py_ocsf_models.objects.cve.CVE",
    "بي_وكسف_موديلس_وبجيكتس_كفس_CVSS_سكور": "py_ocsf_models.objects.cvss.CVSSScore",
    "بي_وكسف_موديلس_وبجيكتس_كلاود_كلاود": "py_ocsf_models.objects.cloud.Cloud",
    "بي_وكسف_موديلس_وبجيكتس_كو_CWE": "py_ocsf_models.objects.cwe.CWE",
    "بي_وكسف_موديلس_وبجيكتس_كومبليانك_ستاتوس_ستاتوس_ID": "py_ocsf_models.objects.compliance_status.StatusID",
    "بي_وكسف_موديلس_وبجيكتس_كومبليانك_كومبليانك": "py_ocsf_models.objects.compliance.Compliance",
    "بي_وكسف_موديلس_وبجيكتس_كونتينير_كونتينير": "py_ocsf_models.objects.container.Container",
    "بي_وكسف_موديلس_وبجيكتس_كيل_سلسلة_فاس_فاس_ID": "py_ocsf_models.objects.kill_chain_phase.PhaseID",
    "بي_وكسف_موديلس_وبجيكتس_كيل_سلسلة_فاس_كيل_سلسلة_فاس": "py_ocsf_models.objects.kill_chain_phase.KillChainPhase",
    "بي_وكسف_موديلس_وبجيكتس_لداب_بيرسون_LDAP_بيرسون": "py_ocsf_models.objects.ldap_person.LDAPPerson",
    "بي_وكسف_موديلس_وبجيكتس_متري_متري": "py_ocsf_models.objects.metric.Metric",
    "بي_وكسف_موديلس_وبجيكتس_ميتاداتا_ستشيما_يكستينسيون": "py_ocsf_models.objects.metadata.SchemaExtension",
    "بي_وكسف_موديلس_وبجيكتس_ميتاداتا_لوجير": "py_ocsf_models.objects.metadata.Logger",
    "بي_وكسف_موديلس_وبجيكتس_ميتاداتا_ميتاداتا": "py_ocsf_models.objects.metadata.Metadata",
    "بي_وكسف_موديلس_وبجيكتس_ميتر_اتاك_MITRE_اتاك": "py_ocsf_models.objects.mitre_attack.MITREAttack",
    "بي_وكسف_موديلس_وبجيكتس_ميتر_اتاك_تاكتيك": "py_ocsf_models.objects.mitre_attack.Tactic",
    "بي_وكسف_موديلس_وبجيكتس_ميتر_اتاك_تيتشنيكوي": "py_ocsf_models.objects.mitre_attack.Technique",
    "بي_وكسف_موديلس_وبجيكتس_ميتر_اتاك_سوب_تيتشنيكوي": "py_ocsf_models.objects.mitre_attack.SubTechnique",
    "بي_وكسف_موديلس_وبجيكتس_نيتورك_ينتيرفاك_نيتورك_نوع": "py_ocsf_models.objects.network_interface.NetworkType",
    "بي_وكسف_موديلس_وبجيكتس_نيتورك_ينتيرفاك_نيتورك_ينتيرفاك": "py_ocsf_models.objects.network_interface.NetworkInterface",
    "بي_وكسف_موديلس_وبجيكتس_وبسيرفابل_ريبوتاتيون": "py_ocsf_models.objects.observable.Reputation",
    "بي_وكسف_موديلس_وبجيكتس_وبسيرفابل_ريبوتاتيون_سكور_ID": "py_ocsf_models.objects.observable.ReputationScoreID",
    "بي_وكسف_موديلس_وبجيكتس_وبسيرفابل_نوع_ID": "py_ocsf_models.objects.observable.TypeID",
    "بي_وكسف_موديلس_وبجيكتس_وبسيرفابل_وبسيرفابل": "py_ocsf_models.objects.observable.Observable",
    "بي_وكسف_موديلس_وبجيكتس_وبيراتينج_سيستيم_نوع_ID": "py_ocsf_models.objects.operating_system.TypeID",
    "بي_وكسف_موديلس_وبجيكتس_وبيراتينج_سيستيم_وبيراتينج_سيستيم": "py_ocsf_models.objects.operating_system.OperatingSystem",
    "بي_وكسف_موديلس_وبجيكتس_ورجانيزاتيون_ورجانيزاتيون": "py_ocsf_models.objects.organization.Organization",
    "بي_وكسف_موديلس_وبجيكتس_ورل_URL": "py_ocsf_models.objects.url.URL",
    "بي_وكسف_موديلس_وبجيكتس_وسير_وسير": "py_ocsf_models.objects.user.User",
    "بي_وكسف_موديلس_وبجيكتس_يبس_EPSS": "py_ocsf_models.objects.epss.EPSS",
    "بي_وكسف_موديلس_وبجيكتس_يفيدينك_ارتيفاكتس_يفيدينك_ارتيفاكتس": "py_ocsf_models.objects.evidence_artifacts.EvidenceArtifacts",
    "بي_وكسف_موديلس_وبجيكتس_يماج_يماج": "py_ocsf_models.objects.image.Image",
    "بي_وكسف_موديلس_وبجيكتس_ينريتشمينت_ينريتشمينت": "py_ocsf_models.objects.enrichment.Enrichment",
    "بي_وكسف_موديلس_يفينتس_أساس_يفينت_أساس_يفينت": "py_ocsf_models.events.base_event.BaseEvent",
    "بي_وكسف_موديلس_يفينتس_فيندينجس_ابليكاتيون_سيكوريتي_بوستور_فيندينج_ابليكاتيون_سيكوريتي_بوستور_فيندينج": "py_ocsf_models.events.findings.application_security_posture_finding.ApplicationSecurityPostureFinding",
    "بي_وكسف_موديلس_يفينتس_فيندينجس_ابليكاتيون_سيكوريتي_بوستور_فيندينج_نوع_يد_ابليكاتيون_سيكوريتي_بوستور_فيندينج_نوع_ID": "py_ocsf_models.events.findings.application_security_posture_finding_type_id.ApplicationSecurityPostureFindingTypeID",
    "بي_وكسف_موديلس_يفينتس_فيندينجس_اكتيفيتي_يد_اكتيفيتي_ID": "py_ocsf_models.events.findings.activity_id.ActivityID",
    "بي_وكسف_موديلس_يفينتس_فيندينجس_ديتيكتيون_فيندينج_ديتيكتيون_فيندينج": "py_ocsf_models.events.findings.detection_finding.DetectionFinding",
    "بي_وكسف_موديلس_يفينتس_فيندينجس_ديتيكتيون_فيندينج_نوع_يد_ديتيكتيون_فيندينج_نوع_ID": "py_ocsf_models.events.findings.detection_finding_type_id.DetectionFindingTypeID",
    "بي_وكسف_موديلس_يفينتس_فيندينجس_ديسبوسيتيون_يد_ديسبوسيتيون_ID": "py_ocsf_models.events.findings.disposition_id.DispositionID",
    "بي_وكسف_موديلس_يفينتس_فيندينجس_ريسك_ليفيل_يد_ريسك_ليفيل_ID": "py_ocsf_models.events.findings.risk_level_id.RiskLevelID",
    "بي_وكسف_موديلس_يفينتس_فيندينجس_ستاتوس_يد_ستاتوس_ID": "py_ocsf_models.events.findings.status_id.StatusID",
    "بي_وكسف_موديلس_يفينتس_فيندينجس_سيفيريتي_يد_سيفيريتي_ID": "py_ocsf_models.events.findings.severity_id.SeverityID",
    "بي_وكسف_موديلس_يفينتس_فيندينجس_فيندينج_فيندينج": "py_ocsf_models.events.findings.finding.Finding",
    "بي_وكسف_موديلس_يفينتس_فيندينجس_كاتيجوري_ويد_كاتيجوري_UID": "py_ocsf_models.events.findings.category_uid.CategoryUID",
    "بي_وكسف_موديلس_يفينتس_فيندينجس_كلاس_ويد_كلاس_UID": "py_ocsf_models.events.findings.class_uid.ClassUID",
    "بي_وكسف_موديلس_يفينتس_فيندينجس_كومبليانك_فيندينج_كومبليانك_فيندينج": "py_ocsf_models.events.findings.compliance_finding.ComplianceFinding",
    "بي_وكسف_موديلس_يفينتس_فيندينجس_كومبليانك_فيندينج_نوع_يد_كومبليانك_فيندينج_نوع_ID": "py_ocsf_models.events.findings.compliance_finding_type_id.ComplianceFindingTypeID",
    "بي_وكسف_موديلس_يفينتس_فيندينجس_كونفيدينك_يد_كونفيدينك_ID": "py_ocsf_models.events.findings.confidence_id.ConfidenceID",
    "بي_وكسف_موديلس_يفينتس_فيندينجس_يمباكت_يد_يمباكت_ID": "py_ocsf_models.events.findings.impact_id.ImpactID",
}

PY_OCSF_MODELS_CONSTS = {
    "بي_وكسف_موديلس_OCSF_فيرسيون": "py_ocsf_models.OCSF_VERSION",
    "بي_وكسف_موديلس_وبجيكتس_ديفيك_ديفيك_نوع_IOT": "py_ocsf_models.objects.device.DeviceType.IOT",
    "بي_وكسف_موديلس_وبجيكتس_فينجيربرينت_الجوريثم_ID_CTPH": "py_ocsf_models.objects.fingerprint.AlgorithmID.CTPH",
    "بي_وكسف_موديلس_وبجيكتس_فينجيربرينت_الجوريثم_ID_MD5": "py_ocsf_models.objects.fingerprint.AlgorithmID.MD5",
    "بي_وكسف_موديلس_وبجيكتس_فينجيربرينت_الجوريثم_ID_SHA_1": "py_ocsf_models.objects.fingerprint.AlgorithmID.SHA_1",
    "بي_وكسف_موديلس_وبجيكتس_فينجيربرينت_الجوريثم_ID_SHA_256": "py_ocsf_models.objects.fingerprint.AlgorithmID.SHA_256",
    "بي_وكسف_موديلس_وبجيكتس_فينجيربرينت_الجوريثم_ID_SHA_512": "py_ocsf_models.objects.fingerprint.AlgorithmID.SHA_512",
    "بي_وكسف_موديلس_وبجيكتس_فينجيربرينت_الجوريثم_ID_TLSH": "py_ocsf_models.objects.fingerprint.AlgorithmID.TLSH",
    "بي_وكسف_موديلس_وبجيكتس_ميتاداتا_OCSF_فيرسيون": "py_ocsf_models.objects.metadata.OCSF_VERSION",
    "بي_وكسف_موديلس_وبجيكتس_وبيراتينج_سيستيم_نوع_ID_AIX": "py_ocsf_models.objects.operating_system.TypeID.AIX",
    "بي_وكسف_موديلس_وبجيكتس_وبيراتينج_سيستيم_نوع_ID_HP_UX": "py_ocsf_models.objects.operating_system.TypeID.HP_UX",
    "بي_وكسف_موديلس_وبجيكتس_وبيراتينج_سيستيم_نوع_ID_IOS": "py_ocsf_models.objects.operating_system.TypeID.IOS",
}

IMPORT_MODULES = ['py_ocsf_models', 'py_ocsf_models.events.base_event', 'py_ocsf_models.events.findings.activity_id', 'py_ocsf_models.events.findings.application_security_posture_finding', 'py_ocsf_models.events.findings.application_security_posture_finding_type_id', 'py_ocsf_models.events.findings.category_uid', 'py_ocsf_models.events.findings.class_uid', 'py_ocsf_models.events.findings.compliance_finding', 'py_ocsf_models.events.findings.compliance_finding_type_id', 'py_ocsf_models.events.findings.confidence_id', 'py_ocsf_models.events.findings.detection_finding', 'py_ocsf_models.events.findings.detection_finding_type_id', 'py_ocsf_models.events.findings.disposition_id', 'py_ocsf_models.events.findings.finding', 'py_ocsf_models.events.findings.impact_id', 'py_ocsf_models.events.findings.risk_level_id', 'py_ocsf_models.events.findings.severity_id', 'py_ocsf_models.events.findings.status_id', 'py_ocsf_models.objects.account', 'py_ocsf_models.objects.affected_software_package', 'py_ocsf_models.objects.analytic', 'py_ocsf_models.objects.api', 'py_ocsf_models.objects.assessment', 'py_ocsf_models.objects.check', 'py_ocsf_models.objects.cloud', 'py_ocsf_models.objects.compliance', 'py_ocsf_models.objects.compliance_status', 'py_ocsf_models.objects.container', 'py_ocsf_models.objects.cve', 'py_ocsf_models.objects.cvss', 'py_ocsf_models.objects.cwe', 'py_ocsf_models.objects.device', 'py_ocsf_models.objects.device_hardware_info', 'py_ocsf_models.objects.dns_query', 'py_ocsf_models.objects.enrichment', 'py_ocsf_models.objects.epss', 'py_ocsf_models.objects.evidence_artifacts', 'py_ocsf_models.objects.finding_info', 'py_ocsf_models.objects.fingerprint', 'py_ocsf_models.objects.geolocation', 'py_ocsf_models.objects.group', 'py_ocsf_models.objects.image', 'py_ocsf_models.objects.kb_article', 'py_ocsf_models.objects.kill_chain_phase', 'py_ocsf_models.objects.ldap_person', 'py_ocsf_models.objects.metadata', 'py_ocsf_models.objects.metric', 'py_ocsf_models.objects.mitre_attack', 'py_ocsf_models.objects.network_interface', 'py_ocsf_models.objects.observable', 'py_ocsf_models.objects.operating_system', 'py_ocsf_models.objects.organization', 'py_ocsf_models.objects.policy', 'py_ocsf_models.objects.product', 'py_ocsf_models.objects.related_event', 'py_ocsf_models.objects.remediation', 'py_ocsf_models.objects.request_elements', 'py_ocsf_models.objects.resource_details', 'py_ocsf_models.objects.response_elements', 'py_ocsf_models.objects.service', 'py_ocsf_models.objects.url', 'py_ocsf_models.objects.user', 'py_ocsf_models.objects.verdict', 'py_ocsf_models.objects.vulnerability_details']
IMPORT_CHECK = r"(?<![\w.])(?:py_ocsf_models)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PY_OCSF_MODELS_HELP = [
    "# py_ocsf_models - مكتبة py_ocsf_models للغة APL",
]

_PY_OCSF_MODELS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _py_ocsf_models_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PY_OCSF_MODELS_CONSTS:
        return PY_OCSF_MODELS_CONSTS[word]
    if word in PY_OCSF_MODELS_FUNCS:
        return PY_OCSF_MODELS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PY_OCSF_MODELS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PY_OCSF_MODELS_TOKEN.sub(_py_ocsf_models_replace, text)

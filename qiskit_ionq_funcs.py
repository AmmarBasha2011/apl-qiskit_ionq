"""مولّد تلقائياً — مكتبة qiskit_ionq لـ APL.

مكتبة qiskit_ionq للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية qiskit_ionq، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

QISKIT_IONQ_FUNCS = {
    "قيسكيت_يونق_ريوريت_روليس_GPI_2_تويك_هل_GPI": "qiskit_ionq.rewrite_rules.GPI2TwiceIsGPI",
    "قيسكيت_يونق_ريوريت_روليس_GPI_2_تويك_هل_GPI_شغّل": "qiskit_ionq.rewrite_rules.GPI2TwiceIsGPI.run",
    "قيسكيت_يونق_ريوريت_روليس_فوس_كونسيكوتيف_MS": "qiskit_ionq.rewrite_rules.FuseConsecutiveMS",
    "قيسكيت_يونق_ريوريت_روليس_فوس_كونسيكوتيف_MS_شغّل": "qiskit_ionq.rewrite_rules.FuseConsecutiveMS.run",
    "قيسكيت_يونق_ريوريت_روليس_فوس_كونسيكوتيف_ZZ": "qiskit_ionq.rewrite_rules.FuseConsecutiveZZ",
    "قيسكيت_يونق_ريوريت_روليس_فوس_كونسيكوتيف_ZZ_شغّل": "qiskit_ionq.rewrite_rules.FuseConsecutiveZZ.run",
    "قيسكيت_يونق_ريوريت_روليس_كانسيل_GPI_2_ادجوينت": "qiskit_ionq.rewrite_rules.CancelGPI2Adjoint",
    "قيسكيت_يونق_ريوريت_روليس_كانسيل_GPI_2_ادجوينت_شغّل": "qiskit_ionq.rewrite_rules.CancelGPI2Adjoint.run",
    "قيسكيت_يونق_ريوريت_روليس_كانسيل_GPI_ادجوينت": "qiskit_ionq.rewrite_rules.CancelGPIAdjoint",
    "قيسكيت_يونق_ريوريت_روليس_كانسيل_GPI_ادجوينت_شغّل": "qiskit_ionq.rewrite_rules.CancelGPIAdjoint.run",
    "قيسكيت_يونق_ريوريت_روليس_كومباكت_مور_ثان_ثري_سينجل_كوبيت_جاتيس": "qiskit_ionq.rewrite_rules.CompactMoreThanThreeSingleQubitGates",
    "قيسكيت_يونق_ريوريت_روليس_كومباكت_مور_ثان_ثري_سينجل_كوبيت_جاتيس_شغّل": "qiskit_ionq.rewrite_rules.CompactMoreThanThreeSingleQubitGates.run",
    "قيسكيت_يونق_ريوريت_روليس_كوموت_GP_هل_ثراوغ_MS": "qiskit_ionq.rewrite_rules.CommuteGPIsThroughMS",
    "قيسكيت_يونق_ريوريت_روليس_كوموت_GP_هل_ثراوغ_MS_شغّل": "qiskit_ionq.rewrite_rules.CommuteGPIsThroughMS.run",
    "قيسكيت_يونق_ريوريت_روليس_كوموت_GP_هل_ثراوغ_ZZ": "qiskit_ionq.rewrite_rules.CommuteGPIsThroughZZ",
    "قيسكيت_يونق_ريوريت_روليس_كوموت_GP_هل_ثراوغ_ZZ_شغّل": "qiskit_ionq.rewrite_rules.CommuteGPIsThroughZZ.run",
    "قيسكيت_يونق_فيرسيون_جلب_فيرسيون_معلومات": "qiskit_ionq.version.get_version_info",
    "قيسكيت_يونق_فيرسيون_جيت_فيرسيون": "qiskit_ionq.version.git_version",
    "قيسكيت_يونق_كونستانتس_API_جوب_ستاتوس": "qiskit_ionq.constants.APIJobStatus",
    "قيسكيت_يونق_كونستانتس_جوب_ستاتوس_طبّق": "qiskit_ionq.constants.JobStatusMap",
    "قيسكيت_يونق_كونستانتس_خطأ_ميتيجاتيون": "qiskit_ionq.constants.ErrorMitigation",
    "قيسكيت_يونق_كونستانتس_نتيجة_فورمات": "qiskit_ionq.constants.ResultFormat",
    "قيسكيت_يونق_هيلبيرس_إعادة_محاولة": "qiskit_ionq.helpers.retry",
    "قيسكيت_يونق_هيلبيرس_باوليس_كوموت": "qiskit_ionq.helpers.paulis_commute",
    "قيسكيت_يونق_هيلبيرس_جلب_ريجيستير_سيزيس_اند_لابيلس": "qiskit_ionq.helpers.get_register_sizes_and_labels",
    "قيسكيت_يونق_هيلبيرس_جلب_ن_كوبيتس": "qiskit_ionq.helpers.get_n_qubits",
    "قيسكيت_يونق_هيلبيرس_جلب_وسير_اجينت": "qiskit_ionq.helpers.get_user_agent",
    "قيسكيت_يونق_هيلبيرس_ديكومبريس_ميتاداتا_نص": "qiskit_ionq.helpers.decompress_metadata_string",
    "قيسكيت_يونق_هيلبيرس_ريسولف_كريدينتيالس": "qiskit_ionq.helpers.resolve_credentials",
    "قيسكيت_يونق_هيلبيرس_ساف_ينكودير": "qiskit_ionq.helpers.SafeEncoder",
    "قيسكيت_يونق_هيلبيرس_ساف_ينكودير_افتراضي": "qiskit_ionq.helpers.SafeEncoder.default",
    "قيسكيت_يونق_هيلبيرس_سيركويت_ريكويريس_قاسم_3": "qiskit_ionq.helpers.circuit_requires_qasm3",
    "قيسكيت_يونق_هيلبيرس_قيسكيت_إلى_يونق": "qiskit_ionq.helpers.qiskit_to_ionq",
    "قيسكيت_يونق_هيلبيرس_قيسكيت_سيرك_إلى_يونق_سيرك": "qiskit_ionq.helpers.qiskit_circ_to_ionq_circ",
    "قيسكيت_يونق_هيلبيرس_كومبريس_إلى_ميتاداتا_نص": "qiskit_ionq.helpers.compress_to_metadata_string",
    "قيسكيت_يونق_هيلبيرس_ناتيف_2_ق_جات": "qiskit_ionq.helpers.native_2q_gate",
    "قيسكيت_يونق_هيلبيرس_نورماليز": "qiskit_ionq.helpers.normalize",
    "قيسكيت_يونق_هيلبيرس_وارن_باد_ترانسبيل_ليفيل": "qiskit_ionq.helpers.warn_bad_transpile_level",
    "قيسكيت_يونق_يكسيبتيونس_يون_QAPI_خطأ": "qiskit_ionq.exceptions.IonQAPIError",
    "قيسكيت_يونق_يكسيبتيونس_يون_QAPI_خطأ_ريس_فور_ستاتوس": "qiskit_ionq.exceptions.IonQAPIError.raise_for_status",
    "قيسكيت_يونق_يكسيبتيونس_يون_QAPI_خطأ_فروم_ريسبونس": "qiskit_ionq.exceptions.IonQAPIError.from_response",
    "قيسكيت_يونق_يكسيبتيونس_يون_Q_باكيند_خطأ": "qiskit_ionq.exceptions.IonQBackendError",
    "قيسكيت_يونق_يكسيبتيونس_يون_Q_باولي_أسّي_خطأ": "qiskit_ionq.exceptions.IonQPauliExponentialError",
    "قيسكيت_يونق_يكسيبتيونس_يون_Q_ترانسبيل_ليفيل_وارنينج": "qiskit_ionq.exceptions.IonQTranspileLevelWarning",
    "قيسكيت_يونق_يكسيبتيونس_يون_Q_جات_خطأ": "qiskit_ionq.exceptions.IonQGateError",
    "قيسكيت_يونق_يكسيبتيونس_يون_Q_جوب_حالة_خطأ": "qiskit_ionq.exceptions.IonQJobStateError",
    "قيسكيت_يونق_يكسيبتيونس_يون_Q_جوب_خطأ": "qiskit_ionq.exceptions.IonQJobError",
    "قيسكيت_يونق_يكسيبتيونس_يون_Q_جوب_فيلور_خطأ": "qiskit_ionq.exceptions.IonQJobFailureError",
    "قيسكيت_يونق_يكسيبتيونس_يون_Q_جوب_مهلة_خطأ": "qiskit_ionq.exceptions.IonQJobTimeoutError",
    "قيسكيت_يونق_يكسيبتيونس_يون_Q_خطأ": "qiskit_ionq.exceptions.IonQError",
    "قيسكيت_يونق_يكسيبتيونس_يون_Q_ريتريابل_خطأ": "qiskit_ionq.exceptions.IonQRetriableError",
    "قيسكيت_يونق_يكسيبتيونس_يون_Q_كريدينتيالس_خطأ": "qiskit_ionq.exceptions.IonQCredentialsError",
    "قيسكيت_يونق_يكسيبتيونس_يون_Q_كلينت_خطأ": "qiskit_ionq.exceptions.IonQClientError",
    "قيسكيت_يونق_يكسيبتيونس_يون_Q_ميد_سيركويت_ميسوريمينت_خطأ": "qiskit_ionq.exceptions.IonQMidCircuitMeasurementError",
    "قيسكيت_يونق_يونق_باكيند_يون_QQPU_باكيند": "qiskit_ionq.ionq_backend.IonQQPUBackend",
    "قيسكيت_يونق_يونق_باكيند_يون_QQPU_باكيند_ويث_اسم": "qiskit_ionq.ionq_backend.IonQQPUBackend.with_name",
    "قيسكيت_يونق_يونق_باكيند_يون_Q_باكيند": "qiskit_ionq.ionq_backend.IonQBackend",
    "قيسكيت_يونق_يونق_باكيند_يون_Q_باكيند_جاتيسيت": "qiskit_ionq.ionq_backend.IonQBackend.gateset",
    "قيسكيت_يونق_يونق_باكيند_يون_Q_باكيند_ريتريف_جوب": "qiskit_ionq.ionq_backend.IonQBackend.retrieve_job",
    "قيسكيت_يونق_يونق_باكيند_يون_Q_باكيند_ريتريف_جوبس": "qiskit_ionq.ionq_backend.IonQBackend.retrieve_jobs",
    "قيسكيت_يونق_يونق_باكيند_يون_Q_باكيند_ستاتوس": "qiskit_ionq.ionq_backend.IonQBackend.status",
    "قيسكيت_يونق_يونق_باكيند_يون_Q_باكيند_شغّل": "qiskit_ionq.ionq_backend.IonQBackend.run",
    "قيسكيت_يونق_يونق_باكيند_يون_Q_باكيند_كاليبراتيون": "qiskit_ionq.ionq_backend.IonQBackend.calibration",
    "قيسكيت_يونق_يونق_باكيند_يون_Q_باكيند_كانسيل_جوب": "qiskit_ionq.ionq_backend.IonQBackend.cancel_job",
    "قيسكيت_يونق_يونق_باكيند_يون_Q_باكيند_كانسيل_جوبس": "qiskit_ionq.ionq_backend.IonQBackend.cancel_jobs",
    "قيسكيت_يونق_يونق_باكيند_يون_Q_سيمولاتور_باكيند": "qiskit_ionq.ionq_backend.IonQSimulatorBackend",
    "قيسكيت_يونق_يونق_باكيند_يون_Q_سيمولاتور_باكيند_ويث_اسم": "qiskit_ionq.ionq_backend.IonQSimulatorBackend.with_name",
    "قيسكيت_يونق_يونق_بروفيدير_باكيند_سيرفيك": "qiskit_ionq.ionq_provider.BackendService",
    "قيسكيت_يونق_يونق_بروفيدير_يون_Q_بروفيدير": "qiskit_ionq.ionq_provider.IonQProvider",
    "قيسكيت_يونق_يونق_بروفيدير_يون_Q_بروفيدير_جلب_باكيند": "qiskit_ionq.ionq_provider.IonQProvider.get_backend",
    "قيسكيت_يونق_يونق_جاتيس_GPI_2_جات": "qiskit_ionq.ionq_gates.GPI2Gate",
    "قيسكيت_يونق_يونق_جاتيس_GPI_جات": "qiskit_ionq.ionq_gates.GPIGate",
    "قيسكيت_يونق_يونق_جاتيس_MS_جات": "qiskit_ionq.ionq_gates.MSGate",
    "قيسكيت_يونق_يونق_جاتيس_ZZ_جات": "qiskit_ionq.ionq_gates.ZZGate",
    "قيسكيت_يونق_يونق_جوب_طبّق_اوتبوت": "qiskit_ionq.ionq_job.map_output",
    "قيسكيت_يونق_يونق_جوب_يون_Q_جوب": "qiskit_ionq.ionq_job.IonQJob",
    "قيسكيت_يونق_يونق_جوب_يون_Q_جوب_جلب_بروبابيليتيس": "qiskit_ionq.ionq_job.IonQJob.get_probabilities",
    "قيسكيت_يونق_يونق_جوب_يون_Q_جوب_جلب_كاونتس": "qiskit_ionq.ionq_job.IonQJob.get_counts",
    "قيسكيت_يونق_يونق_جوب_يون_Q_جوب_جلب_ميموري": "qiskit_ionq.ionq_job.IonQJob.get_memory",
    "قيسكيت_يونق_يونق_جوب_يون_Q_جوب_ستاتوس": "qiskit_ionq.ionq_job.IonQJob.status",
    "قيسكيت_يونق_يونق_جوب_يون_Q_جوب_سوبميت": "qiskit_ionq.ionq_job.IonQJob.submit",
    "قيسكيت_يونق_يونق_جوب_يون_Q_جوب_كانسيل": "qiskit_ionq.ionq_job.IonQJob.cancel",
    "قيسكيت_يونق_يونق_جوب_يون_Q_جوب_كومبيليد_سيركويت": "qiskit_ionq.ionq_job.IonQJob.compiled_circuit",
    "قيسكيت_يونق_يونق_جوب_يون_Q_جوب_نتيجة": "qiskit_ionq.ionq_job.IonQJob.result",
    "قيسكيت_يونق_يونق_سيسيون_سيسيون": "qiskit_ionq.ionq_session.Session",
    "قيسكيت_يونق_يونق_سيسيون_سيسيون_أغلق": "qiskit_ionq.ionq_session.Session.close",
    "قيسكيت_يونق_يونق_سيسيون_سيسيون_ديتيلس": "qiskit_ionq.ionq_session.Session.details",
    "قيسكيت_يونق_يونق_سيسيون_سيسيون_ستاتوس": "qiskit_ionq.ionq_session.Session.status",
    "قيسكيت_يونق_يونق_سيسيون_سيسيون_شغّل": "qiskit_ionq.ionq_session.Session.run",
    "قيسكيت_يونق_يونق_سيسيون_سيسيون_فروم_يد": "qiskit_ionq.ionq_session.Session.from_id",
    "قيسكيت_يونق_يونق_سيسيون_سيسيون_كانسيل": "qiskit_ionq.ionq_session.Session.cancel",
    "قيسكيت_يونق_يونق_سيسيون_سيسيون_وساج": "qiskit_ionq.ionq_session.Session.usage",
    "قيسكيت_يونق_يونق_كلينت_تشاراكتيريزاتيون": "qiskit_ionq.ionq_client.Characterization",
    "قيسكيت_يونق_يونق_كلينت_جوب_يستيمات": "qiskit_ionq.ionq_client.JobEstimate",
    "قيسكيت_يونق_يونق_كلينت_جوب_يستيمات_إلى_قاموس": "qiskit_ionq.ionq_client.JobEstimate.to_dict",
    "قيسكيت_يونق_يونق_كلينت_يون_Q_كلينت": "qiskit_ionq.ionq_client.IonQClient",
    "قيسكيت_يونق_يونق_كلينت_يون_Q_كلينت_احذف_جوب": "qiskit_ionq.ionq_client.IonQClient.delete_job",
    "قيسكيت_يونق_يونق_كلينت_يون_Q_كلينت_بوت": "qiskit_ionq.ionq_client.IonQClient.put",
    "قيسكيت_يونق_يونق_كلينت_يون_Q_كلينت_بوست": "qiskit_ionq.ionq_client.IonQClient.post",
    "قيسكيت_يونق_يونق_كلينت_يون_Q_كلينت_جلب_ارتيفاكت": "qiskit_ionq.ionq_client.IonQClient.get_artifact",
    "قيسكيت_يونق_يونق_كلينت_يون_Q_كلينت_جلب_ريسولتس": "qiskit_ionq.ionq_client.IonQClient.get_results",
    "قيسكيت_يونق_يونق_كلينت_يون_Q_كلينت_جلب_كاليبراتيون_بيانات": "qiskit_ionq.ionq_client.IonQClient.get_calibration_data",
    "قيسكيت_يونق_يونق_كلينت_يون_Q_كلينت_جلب_لاتيست_كاليبراتيون": "qiskit_ionq.ionq_client.IonQClient.get_latest_calibration",
    "قيسكيت_يونق_يونق_كلينت_يون_Q_كلينت_جلب_ويث_إعادة_محاولة": "qiskit_ionq.ionq_client.IonQClient.get_with_retry",
    "قيسكيت_يونق_يونق_كلينت_يون_Q_كلينت_ريتريف_جوب": "qiskit_ionq.ionq_client.IonQClient.retrieve_job",
    "قيسكيت_يونق_يونق_كلينت_يون_Q_كلينت_سوبميت_جوب": "qiskit_ionq.ionq_client.IonQClient.submit_job",
    "قيسكيت_يونق_يونق_كلينت_يون_Q_كلينت_كانسيل_جوب": "qiskit_ionq.ionq_client.IonQClient.cancel_job",
    "قيسكيت_يونق_يونق_كلينت_يون_Q_كلينت_كانسيل_جوبس": "qiskit_ionq.ionq_client.IonQClient.cancel_jobs",
    "قيسكيت_يونق_يونق_كلينت_يون_Q_كلينت_ماك_مسار": "qiskit_ionq.ionq_client.IonQClient.make_path",
    "قيسكيت_يونق_يونق_كلينت_يون_Q_كلينت_يستيمات_جوب": "qiskit_ionq.ionq_client.IonQClient.estimate_job",
    "قيسكيت_يونق_يونق_نتيجة_يون_Q_نتيجة": "qiskit_ionq.ionq_result.IonQResult",
    "قيسكيت_يونق_يونق_نتيجة_يون_Q_نتيجة_جلب_بروبابيليتيس": "qiskit_ionq.ionq_result.IonQResult.get_probabilities",
    "قيسكيت_يونق_يونق_وبتيميزير_بلوجين_ترابيد_يون_وبتيميزير_بلوجين": "qiskit_ionq.ionq_optimizer_plugin.TrappedIonOptimizerPlugin",
    "قيسكيت_يونق_يونق_وبتيميزير_بلوجين_ترابيد_يون_وبتيميزير_بلوجين_باس_ماناجير": "qiskit_ionq.ionq_optimizer_plugin.TrappedIonOptimizerPlugin.pass_manager",
    "قيسكيت_يونق_يونق_وبتيميزير_بلوجين_ترابيد_يون_وبتيميزير_بلوجين_سيمبل_روليس": "qiskit_ionq.ionq_optimizer_plugin.TrappedIonOptimizerPluginSimpleRules",
    "قيسكيت_يونق_يونق_وبتيميزير_بلوجين_ترابيد_يون_وبتيميزير_بلوجين_سيمبل_روليس_باس_ماناجير": "qiskit_ionq.ionq_optimizer_plugin.TrappedIonOptimizerPluginSimpleRules.pass_manager",
    "قيسكيت_يونق_يونق_وبتيميزير_بلوجين_ترابيد_يون_وبتيميزير_بلوجين_كومباكت_جاتيس": "qiskit_ionq.ionq_optimizer_plugin.TrappedIonOptimizerPluginCompactGates",
    "قيسكيت_يونق_يونق_وبتيميزير_بلوجين_ترابيد_يون_وبتيميزير_بلوجين_كومباكت_جاتيس_باس_ماناجير": "qiskit_ionq.ionq_optimizer_plugin.TrappedIonOptimizerPluginCompactGates.pass_manager",
    "قيسكيت_يونق_يونق_وبتيميزير_بلوجين_ترابيد_يون_وبتيميزير_بلوجين_كوموت_جبي_2_ثراوغ_مس": "qiskit_ionq.ionq_optimizer_plugin.TrappedIonOptimizerPluginCommuteGpi2ThroughMs",
    "قيسكيت_يونق_يونق_وبتيميزير_بلوجين_ترابيد_يون_وبتيميزير_بلوجين_كوموت_جبي_2_ثراوغ_مس_باس_ماناجير": "qiskit_ionq.ionq_optimizer_plugin.TrappedIonOptimizerPluginCommuteGpi2ThroughMs.pass_manager",
    "قيسكيت_يونق_يونق_وبتيميزير_بلوجين_كوستوم_باس_ماناجير": "qiskit_ionq.ionq_optimizer_plugin.CustomPassManager",
    "قيسكيت_يونق_يونق_وبتيميزير_بلوجين_كوستوم_باس_ماناجير_شغّل": "qiskit_ionq.ionq_optimizer_plugin.CustomPassManager.run",
    "قيسكيت_يونق_يونق_يكويفالينك_ليبراري_أضف_يكويفالينسيس": "qiskit_ionq.ionq_equivalence_library.add_equivalences",
    "قيسكيت_يونق_يونق_يكويفالينك_ليبراري_جبي_2_جات_يكويفالينك": "qiskit_ionq.ionq_equivalence_library.gpi2_gate_equivalence",
    "قيسكيت_يونق_يونق_يكويفالينك_ليبراري_جبي_جات_يكويفالينك": "qiskit_ionq.ionq_equivalence_library.gpi_gate_equivalence",
    "قيسكيت_يونق_يونق_يكويفالينك_ليبراري_ز_جات_يكويفالينك": "qiskit_ionq.ionq_equivalence_library.zz_gate_equivalence",
    "قيسكيت_يونق_يونق_يكويفالينك_ليبراري_كس_جات_يكويفالينك_فيا_ز": "qiskit_ionq.ionq_equivalence_library.cx_gate_equivalence_via_zz",
    "قيسكيت_يونق_يونق_يكويفالينك_ليبراري_كس_جات_يكويفالينك_فيا_مس": "qiskit_ionq.ionq_equivalence_library.cx_gate_equivalence_via_ms",
    "قيسكيت_يونق_يونق_يكويفالينك_ليبراري_و_جات_يكويفالينك": "qiskit_ionq.ionq_equivalence_library.u_gate_equivalence",
}

QISKIT_IONQ_CONSTS = {
    "قيسكيت_يونق_فيرسيون_فيرسيون_INFO": "qiskit_ionq.version.VERSION_INFO",
    "قيسكيت_يونق_كونستانتس_نتيجة_فورمات_SHOTS_V2": "qiskit_ionq.constants.ResultFormat.SHOTS_V2",
    "قيسكيت_يونق_كونستانتس_نتيجة_فورمات_بروبابيليتيس_V2": "qiskit_ionq.constants.ResultFormat.PROBABILITIES_V2",
    "قيسكيت_يونق_كونستانتس_نتيجة_فورمات_هيستوجرام_V2": "qiskit_ionq.constants.ResultFormat.HISTOGRAM_V2",
    "قيسكيت_يونق_يونق_باكيند_TYPE_تشيكينج": "qiskit_ionq.ionq_backend.TYPE_CHECKING",
    "قيسكيت_يونق_يونق_جوب_TYPE_تشيكينج": "qiskit_ionq.ionq_job.TYPE_CHECKING",
    "قيسكيت_يونق_يونق_كلينت_TYPE_تشيكينج": "qiskit_ionq.ionq_client.TYPE_CHECKING",
}

IMPORT_MODULES = ['qiskit_ionq', 'qiskit_ionq.constants', 'qiskit_ionq.exceptions', 'qiskit_ionq.helpers', 'qiskit_ionq.ionq_backend', 'qiskit_ionq.ionq_client', 'qiskit_ionq.ionq_equivalence_library', 'qiskit_ionq.ionq_gates', 'qiskit_ionq.ionq_job', 'qiskit_ionq.ionq_optimizer_plugin', 'qiskit_ionq.ionq_provider', 'qiskit_ionq.ionq_result', 'qiskit_ionq.ionq_session', 'qiskit_ionq.rewrite_rules', 'qiskit_ionq.version']
IMPORT_CHECK = r"(?<![\w.])(?:qiskit_ionq)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

QISKIT_IONQ_HELP = [
    "# qiskit_ionq - مكتبة qiskit_ionq للغة APL",
]

_QISKIT_IONQ_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _qiskit_ionq_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in QISKIT_IONQ_CONSTS:
        return QISKIT_IONQ_CONSTS[word]
    if word in QISKIT_IONQ_FUNCS:
        return QISKIT_IONQ_FUNCS[word] + (open_paren or "")
    return match.group(0)


def QISKIT_IONQ_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _QISKIT_IONQ_TOKEN.sub(_qiskit_ionq_replace, text)

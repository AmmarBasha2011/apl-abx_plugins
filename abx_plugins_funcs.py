"""مولّد تلقائياً — مكتبة abx_plugins لـ APL.

مكتبة abx_plugins للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية abx_plugins، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ABX_PLUGINS_FUNCS = {
    "ابكس_بلوجينس_بلوجينس_أساس_تيست_وتيلس_اسيرت_يسولاتيد_سنابشوت_ينف": "abx_plugins.plugins.base.test_utils.assert_isolated_snapshot_env",
    "ابكس_بلوجينس_بلوجينس_أساس_تيست_وتيلس_بارس_جسونل_اوتبوت": "abx_plugins.plugins.base.test_utils.parse_jsonl_output",
    "ابكس_بلوجينس_بلوجينس_أساس_تيست_وتيلس_بارس_جسونل_ريكوردس": "abx_plugins.plugins.base.test_utils.parse_jsonl_records",
    "ابكس_بلوجينس_بلوجينس_أساس_تيست_وتيلس_جد_سنابشوت_ينف_مسار_كوليسيونس": "abx_plugins.plugins.base.test_utils.find_snapshot_env_path_collisions",
    "ابكس_بلوجينس_بلوجينس_أساس_تيست_وتيلس_جلب_بلوجين_دير": "abx_plugins.plugins.base.test_utils.get_plugin_dir",
    "ابكس_بلوجينس_بلوجينس_أساس_تيست_وتيلس_جلب_ريكويريد_بيناريس": "abx_plugins.plugins.base.test_utils.get_required_binaries",
    "ابكس_بلوجينس_بلوجينس_أساس_تيست_وتيلس_جلب_هوك_سكريبت": "abx_plugins.plugins.base.test_utils.get_hook_script",
    "ابكس_بلوجينس_بلوجينس_أساس_تيست_وتيلس_جلب_هيدراتيد_ريكويريد_بيناريس": "abx_plugins.plugins.base.test_utils.get_hydrated_required_binaries",
    "ابكس_بلوجينس_بلوجينس_أساس_تيست_وتيلس_حمّل_بلوجين_إعداد": "abx_plugins.plugins.base.test_utils.load_plugin_config",
    "ابكس_بلوجينس_بلوجينس_أساس_تيست_وتيلس_شغّل_هوك": "abx_plugins.plugins.base.test_utils.run_hook",
    "ابكس_بلوجينس_بلوجينس_أساس_تيست_وتيلس_شغّل_هوك_اند_بارس": "abx_plugins.plugins.base.test_utils.run_hook_and_parse",
    "ابكس_بلوجينس_بلوجينس_أساس_وتيلس_إعداد_ستشيما_دوكومينت": "abx_plugins.plugins.base.utils.ConfigSchemaDocument",
    "ابكس_بلوجينس_بلوجينس_أساس_وتيلس_إعداد_ستشيما_دوكومينت_فاليدات_ريكويريد_بيناريس": "abx_plugins.plugins.base.utils.ConfigSchemaDocument.validate_required_binaries",
    "ابكس_بلوجينس_بلوجينس_أساس_وتيلس_ابلي_يكسيك_ينف": "abx_plugins.plugins.base.utils.apply_exec_env",
    "ابكس_بلوجينس_بلوجينس_أساس_وتيلس_اكتب_نص_اتوميك": "abx_plugins.plugins.base.utils.write_text_atomic",
    "ابكس_بلوجينس_بلوجينس_أساس_وتيلس_بارس_يكسترا_هوك_ارجس": "abx_plugins.plugins.base.utils.parse_extra_hook_args",
    "ابكس_بلوجينس_بلوجينس_أساس_وتيلس_برينت_اند_فلوش": "abx_plugins.plugins.base.utils.print_and_flush",
    "ابكس_بلوجينس_بلوجينس_أساس_وتيلس_بويلد_إعداد_موديل": "abx_plugins.plugins.base.utils.build_config_model",
    "ابكس_بلوجينس_بلوجينس_أساس_وتيلس_جد_ارتيكل_هتمل_ساورك": "abx_plugins.plugins.base.utils.find_article_html_source",
    "ابكس_بلوجينس_بلوجينس_أساس_وتيلس_جد_هتمل_ساورك": "abx_plugins.plugins.base.utils.find_html_source",
    "ابكس_بلوجينس_بلوجينس_أساس_وتيلس_جلب_إعداد": "abx_plugins.plugins.base.utils.get_config",
    "ابكس_بلوجينس_بلوجينس_أساس_وتيلس_جلب_بيرسوناس_دير": "abx_plugins.plugins.base.utils.get_personas_dir",
    "ابكس_بلوجينس_بلوجينس_أساس_وتيلس_جلب_ليب_دير": "abx_plugins.plugins.base.utils.get_lib_dir",
    "ابكس_بلوجينس_بلوجينس_أساس_وتيلس_جلب_يكسترا_كونتيكست": "abx_plugins.plugins.base.utils.get_extra_context",
    "ابكس_بلوجينس_بلوجينس_أساس_وتيلس_حمّل_إعداد": "abx_plugins.plugins.base.utils.load_config",
    "ابكس_بلوجينس_بلوجينس_أساس_وتيلس_ريسولف_الياس": "abx_plugins.plugins.base.utils.resolve_alias",
    "ابكس_بلوجينس_بلوجينس_أساس_وتيلس_ريسولف_بلوجين_إعداد": "abx_plugins.plugins.base.utils.resolve_plugin_config",
    "ابكس_بلوجينس_بلوجينس_أساس_وتيلس_ريسولف_بلوجين_كونفيجس": "abx_plugins.plugins.base.utils.resolve_plugin_configs",
    "ابكس_بلوجينس_بلوجينس_أساس_وتيلس_ميرج_EXTRA_كونتيكست": "abx_plugins.plugins.base.utils.merge_EXTRA_CONTEXT",
    "ابكس_بلوجينس_بلوجينس_أساس_وتيلس_نورماليز_إعداد_قيمة": "abx_plugins.plugins.base.utils.normalize_config_value",
    "ابكس_بلوجينس_بلوجينس_أساس_وتيلس_يملك_ستاتيكفيل_اوتبوت": "abx_plugins.plugins.base.utils.has_staticfile_output",
    "ابكس_بلوجينس_بلوجينس_أساس_وتيلس_يملك_نيتسكاب_كوكي_ينتريس": "abx_plugins.plugins.base.utils.has_netscape_cookie_entries",
    "ابكس_بلوجينس_بلوجينس_أساس_وتيلس_يميت_ارتشيف_نتيجة_ريكورد": "abx_plugins.plugins.base.utils.emit_archive_result_record",
    "ابكس_بلوجينس_بلوجينس_أساس_وتيلس_يميت_بيناري_ريكويست_ريكورد": "abx_plugins.plugins.base.utils.emit_binary_request_record",
    "ابكس_بلوجينس_بلوجينس_أساس_وتيلس_يميت_تاج_ريكورد": "abx_plugins.plugins.base.utils.emit_tag_record",
    "ابكس_بلوجينس_بلوجينس_أساس_وتيلس_يميت_سنابشوت_ريكورد": "abx_plugins.plugins.base.utils.emit_snapshot_record",
    "ابكس_بلوجينس_بلوجينس_أساس_وتيلس_يميت_ينستاليد_بيناري_ريكورد": "abx_plugins.plugins.base.utils.emit_installed_binary_record",
    "ابكس_بلوجينس_بلوجينس_أساس_وتيلس_ينفورك_ليب_بيرميسيونس": "abx_plugins.plugins.base.utils.enforce_lib_permissions",
    "ابكس_بلوجينس_بلوجينس_أساس_ورل_كلينينج_سانيتيز_يكستراكتيد_ورل": "abx_plugins.plugins.base.url_cleaning.sanitize_extracted_url",
    "ابكس_بلوجينس_بلوجينس_ارتشيفيويباج_ريبلي_بريفيو_بريفيو_ريسبونس_هيديرس": "abx_plugins.plugins.archivewebpage.replay_preview.preview_response_headers",
    "ابكس_بلوجينس_بلوجينس_ارتشيفيويباج_ريبلي_بريفيو_جد_يكستينسيون_دير": "abx_plugins.plugins.archivewebpage.replay_preview.find_extension_dir",
    "ابكس_بلوجينس_بلوجينس_ارتشيفيويباج_ريبلي_بريفيو_ريندير_بريفيو_هتمل": "abx_plugins.plugins.archivewebpage.replay_preview.render_preview_html",
    "ابكس_بلوجينس_بلوجينس_ارتشيفيويباج_ريبلي_بريفيو_سيرف_ريبلي_اسيت": "abx_plugins.plugins.archivewebpage.replay_preview.serve_replay_asset",
    "ابكس_بلوجينس_بلوجينس_ارتشيفيويباج_ريبلي_بريفيو_هل_ريبلي_تارجيت": "abx_plugins.plugins.archivewebpage.replay_preview.is_replay_target",
    "ابكس_بلوجينس_بلوجينس_بارس_تكست_ورلس_عند_سنابشوت_71_بارس_تكست_ورلس_أضف_ورلس_فروم_نص_مقطع": "abx_plugins.plugins.parse_txt_urls.on_Snapshot__71_parse_txt_urls.add_urls_from_text_chunk",
    "ابكس_بلوجينس_بلوجينس_بارس_تكست_ورلس_عند_سنابشوت_71_بارس_تكست_ورلس_بيرسيست_ريكوردس": "abx_plugins.plugins.parse_txt_urls.on_Snapshot__71_parse_txt_urls.persist_records",
    "ابكس_بلوجينس_بلوجينس_بارس_تكست_ورلس_عند_سنابشوت_71_بارس_تكست_ورلس_جد_كل_ورلس": "abx_plugins.plugins.parse_txt_urls.on_Snapshot__71_parse_txt_urls.find_all_urls",
    "ابكس_بلوجينس_بلوجينس_بارس_تكست_ورلس_عند_سنابشوت_71_بارس_تكست_ورلس_جلب_اوتبوت_ملف": "abx_plugins.plugins.parse_txt_urls.on_Snapshot__71_parse_txt_urls.get_output_file",
    "ابكس_بلوجينس_بلوجينس_بارس_تكست_ورلس_عند_سنابشوت_71_بارس_تكست_ورلس_فيكس_ورل_فروم_ماركدون": "abx_plugins.plugins.parse_txt_urls.on_Snapshot__71_parse_txt_urls.fix_url_from_markdown",
    "ابكس_بلوجينس_بلوجينس_بارس_تكست_ورلس_عند_سنابشوت_71_بارس_تكست_ورلس_قسّم_فاصلة_سيباراتيد_ورلس": "abx_plugins.plugins.parse_txt_urls.on_Snapshot__71_parse_txt_urls.split_comma_separated_urls",
    "ابكس_بلوجينس_بلوجينس_بارس_تكست_ورلس_عند_سنابشوت_71_بارس_تكست_ورلس_يميت_نتيجة": "abx_plugins.plugins.parse_txt_urls.on_Snapshot__71_parse_txt_urls.emit_result",
    "ابكس_بلوجينس_بلوجينس_ترافيلاتورا_عند_سنابشوت_59_ترافيلاتورا_جلب_ينابليد_فورماتس": "abx_plugins.plugins.trafilatura.on_Snapshot__59_trafilatura.get_enabled_formats",
    "ابكس_بلوجينس_بلوجينس_ترافيلاتورا_عند_سنابشوت_59_ترافيلاتورا_شغّل_ترافيلاتورا": "abx_plugins.plugins.trafilatura.on_Snapshot__59_trafilatura.run_trafilatura",
    "ابكس_بلوجينس_بلوجينس_ترافيلاتورا_عند_سنابشوت_59_ترافيلاتورا_مين": "abx_plugins.plugins.trafilatura.on_Snapshot__59_trafilatura.main",
    "ابكس_بلوجينس_بلوجينس_ترافيلاتورا_عند_سنابشوت_59_ترافيلاتورا_يكستراكت_ترافيلاتورا": "abx_plugins.plugins.trafilatura.on_Snapshot__59_trafilatura.extract_trafilatura",
    "ابكس_بلوجينس_بلوجينس_ديفودل_عند_سنابشوت_57_ديفودل_مين": "abx_plugins.plugins.defuddle.on_Snapshot__57_defuddle.main",
    "ابكس_بلوجينس_بلوجينس_ديفودل_عند_سنابشوت_57_ديفودل_يكستراكت_ديفودل": "abx_plugins.plugins.defuddle.on_Snapshot__57_defuddle.extract_defuddle",
    "ابكس_بلوجينس_بلوجينس_ريدابيليتي_عند_سنابشوت_56_ريدابيليتي_يكستراكت_ريدابيليتي": "abx_plugins.plugins.readability.on_Snapshot__56_readability.extract_readability",
    "ابكس_بلوجينس_بلوجينس_سيرتش_باكيند_ريبجريب_سيرتش_تكرار_سيرتش": "abx_plugins.plugins.search_backend_ripgrep.search.iter_search",
    "ابكس_بلوجينس_بلوجينس_سيرتش_باكيند_ريبجريب_سيرتش_سيرتش": "abx_plugins.plugins.search_backend_ripgrep.search.search",
    "ابكس_بلوجينس_بلوجينس_سيرتش_باكيند_ريبجريب_سيرتش_فلوش": "abx_plugins.plugins.search_backend_ripgrep.search.flush",
    "ابكس_بلوجينس_بلوجينس_سيرتش_باكيند_سقليت_سيرتش_جلب_دب_مسار": "abx_plugins.plugins.search_backend_sqlite.search.get_db_path",
    "ابكس_بلوجينس_بلوجينس_سيرتش_باكيند_سقليت_سيرتش_سيرتش": "abx_plugins.plugins.search_backend_sqlite.search.search",
    "ابكس_بلوجينس_بلوجينس_سيرتش_باكيند_سقليت_سيرتش_فلوش": "abx_plugins.plugins.search_backend_sqlite.search.flush",
    "ابكس_بلوجينس_بلوجينس_سيرتش_باكيند_سونيك_دايمون_إعداد_قيمة": "abx_plugins.plugins.search_backend_sonic.daemon.config_value",
    "ابكس_بلوجينس_بلوجينس_سيرتش_باكيند_سونيك_دايمون_بريبار_سونيك_دايمون": "abx_plugins.plugins.search_backend_sonic.daemon.prepare_sonic_daemon",
    "ابكس_بلوجينس_بلوجينس_سيرتش_باكيند_سونيك_دايمون_بويلد_إعداد_نص": "abx_plugins.plugins.search_backend_sonic.daemon.build_config_text",
    "ابكس_بلوجينس_بلوجينس_سيرتش_باكيند_سونيك_دايمون_جلب_سونيك_دير": "abx_plugins.plugins.search_backend_sonic.daemon.get_sonic_dir",
    "ابكس_بلوجينس_بلوجينس_سيرتش_باكيند_سونيك_دايمون_جلب_سونيك_سوبيرفيسورد_وركير": "abx_plugins.plugins.search_backend_sonic.daemon.get_sonic_supervisord_worker",
    "ابكس_بلوجينس_بلوجينس_سيرتش_باكيند_سونيك_دايمون_سوبيرفيسورد_ينفيرونمينت": "abx_plugins.plugins.search_backend_sonic.daemon.supervisord_environment",
    "ابكس_بلوجينس_بلوجينس_سيرتش_باكيند_سونيك_دايمون_سونيك_دايمون_بدء_ريكورد": "abx_plugins.plugins.search_backend_sonic.daemon.SonicDaemonStartRecord",
    "ابكس_بلوجينس_بلوجينس_سيرتش_باكيند_سونيك_دايمون_سونيك_دايمون_بدء_يفينت": "abx_plugins.plugins.search_backend_sonic.daemon.SonicDaemonStartEvent",
    "ابكس_بلوجينس_بلوجينس_سيرتش_باكيند_سونيك_دايمون_سونيك_دايمون_بدء_يفينت_إلى_جسون": "abx_plugins.plugins.search_backend_sonic.daemon.SonicDaemonStartEvent.to_json",
    "ابكس_بلوجينس_بلوجينس_سيرتش_باكيند_سونيك_دايمون_سونيك_دايمون_بدء_يفينت_إلى_ريكورد": "abx_plugins.plugins.search_backend_sonic.daemon.SonicDaemonStartEvent.to_record",
    "ابكس_بلوجينس_بلوجينس_سيرتش_باكيند_سونيك_دايمون_سونيك_دايمون_بدء_يفينت_فروم_ريكورد": "abx_plugins.plugins.search_backend_sonic.daemon.SonicDaemonStartEvent.from_record",
    "ابكس_بلوجينس_بلوجينس_سيرتش_باكيند_سونيك_دايمون_سونيك_دايمون_بيند_هوست": "abx_plugins.plugins.search_backend_sonic.daemon.sonic_daemon_bind_host",
    "ابكس_بلوجينس_بلوجينس_سيرتش_باكيند_سونيك_دايمون_سونيك_سوبيرفيسور_وركير": "abx_plugins.plugins.search_backend_sonic.daemon.SonicSupervisorWorker",
    "ابكس_بلوجينس_بلوجينس_سيرتش_باكيند_سونيك_دايمون_هل_بورت_ليستينينج": "abx_plugins.plugins.search_backend_sonic.daemon.is_port_listening",
    "ابكس_بلوجينس_بلوجينس_سيرتش_باكيند_سونيك_دايمون_هل_سونيك_باكيند_ينابليد": "abx_plugins.plugins.search_backend_sonic.daemon.is_sonic_backend_enabled",
    "ابكس_بلوجينس_بلوجينس_سيرتش_باكيند_سونيك_سيرتش_سيرتش": "abx_plugins.plugins.search_backend_sonic.search.search",
    "ابكس_بلوجينس_بلوجينس_سيرتش_باكيند_سونيك_سيرتش_فلوش": "abx_plugins.plugins.search_backend_sonic.search.flush",
    "ابكس_بلوجينس_بلوجينس_سينجليفيل_عند_سنابشوت_50_سينجليفيل_تيمب_مسار_فور": "abx_plugins.plugins.singlefile.on_Snapshot__50_singlefile.temp_path_for",
    "ابكس_بلوجينس_بلوجينس_سينجليفيل_عند_سنابشوت_50_سينجليفيل_جلب_بروسير_كدب_ورل": "abx_plugins.plugins.singlefile.on_Snapshot__50_singlefile.get_browser_cdp_url",
    "ابكس_بلوجينس_بلوجينس_سينجليفيل_عند_سنابشوت_50_سينجليفيل_ساف_سينجليفيل": "abx_plugins.plugins.singlefile.on_Snapshot__50_singlefile.save_singlefile",
    "ابكس_بلوجينس_بلوجينس_سينجليفيل_عند_سنابشوت_50_سينجليفيل_ساف_سينجليفيل_ويث_يكستينسيون": "abx_plugins.plugins.singlefile.on_Snapshot__50_singlefile.save_singlefile_with_extension",
    "ابكس_بلوجينس_بلوجينس_سينجليفيل_عند_سنابشوت_50_سينجليفيل_ساف_سينجليفيل_ويث_يكستينسيون_سيرياليزيد": "abx_plugins.plugins.singlefile.on_Snapshot__50_singlefile.save_singlefile_with_extension_serialized",
    "ابكس_بلوجينس_بلوجينس_سينجليفيل_عند_سنابشوت_50_سينجليفيل_سوماريز_خطأ": "abx_plugins.plugins.singlefile.on_Snapshot__50_singlefile.summarize_error",
    "ابكس_بلوجينس_بلوجينس_سينجليفيل_عند_سنابشوت_50_سينجليفيل_شغّل_تشروم_وتيلس": "abx_plugins.plugins.singlefile.on_Snapshot__50_singlefile.run_chrome_utils",
    "ابكس_بلوجينس_بلوجينس_كلاوديكود_كلاوديكود_وتيلس_بويلد_سيستيم_برومبت": "abx_plugins.plugins.claudecode.claudecode_utils.build_system_prompt",
    "ابكس_بلوجينس_بلوجينس_كلاوديكود_كلاوديكود_وتيلس_جلب_سنابشوت_ميتاداتا": "abx_plugins.plugins.claudecode.claudecode_utils.get_snapshot_metadata",
    "ابكس_بلوجينس_بلوجينس_كلاوديكود_كلاوديكود_وتيلس_جلب_كراول_ميتاداتا": "abx_plugins.plugins.claudecode.claudecode_utils.get_crawl_metadata",
    "ابكس_بلوجينس_بلوجينس_كلاوديكود_كلاوديكود_وتيلس_سنابشوت_ميتاداتا": "abx_plugins.plugins.claudecode.claudecode_utils.SnapshotMetadata",
    "ابكس_بلوجينس_بلوجينس_كلاوديكود_كلاوديكود_وتيلس_شغّل_كلاود_كود": "abx_plugins.plugins.claudecode.claudecode_utils.run_claude_code",
    "ابكس_بلوجينس_بلوجينس_كلاوديكود_كلاوديكود_وتيلس_يكستراكتور_اوتبوت": "abx_plugins.plugins.claudecode.claudecode_utils.ExtractorOutput",
    "ابكس_بلوجينس_بلوجينس_ميركوري_عند_سنابشوت_57_ميركوري_يكستراكت_ميركوري": "abx_plugins.plugins.mercury.on_Snapshot__57_mercury.extract_mercury",
    "ابكس_بلوجينس_بلوجينس_هاشيس_عند_سنابشوت_93_هاشيس_إنشاء_هاشيس": "abx_plugins.plugins.hashes.on_Snapshot__93_hashes.create_hashes",
    "ابكس_بلوجينس_بلوجينس_هاشيس_عند_سنابشوت_93_هاشيس_بويلد_ميركل_تري": "abx_plugins.plugins.hashes.on_Snapshot__93_hashes.build_merkle_tree",
    "ابكس_بلوجينس_بلوجينس_هاشيس_عند_سنابشوت_93_هاشيس_شا_256_بيانات": "abx_plugins.plugins.hashes.on_Snapshot__93_hashes.sha256_data",
    "ابكس_بلوجينس_بلوجينس_هاشيس_عند_سنابشوت_93_هاشيس_شا_256_ملف": "abx_plugins.plugins.hashes.on_Snapshot__93_hashes.sha256_file",
    "ابكس_بلوجينس_بلوجينس_هاشيس_عند_سنابشوت_93_هاشيس_فورمات_اوتبوت_نص": "abx_plugins.plugins.hashes.on_Snapshot__93_hashes.format_output_str",
    "ابكس_بلوجينس_بلوجينس_هاشيس_عند_سنابشوت_93_هاشيس_كوليكت_فيليس": "abx_plugins.plugins.hashes.on_Snapshot__93_hashes.collect_files",
    "ابكس_بلوجينس_بلوجينس_وبينداتالودير_عند_سنابشوت_60_وبينداتالودير_جد_بدف_ساورسيس": "abx_plugins.plugins.opendataloader.on_Snapshot__60_opendataloader.find_pdf_sources",
    "ابكس_بلوجينس_بلوجينس_وبينداتالودير_عند_سنابشوت_60_وبينداتالودير_وبينداتالودير_شغّل_خطأ": "abx_plugins.plugins.opendataloader.on_Snapshot__60_opendataloader.OpendataloaderRunError",
    "ابكس_بلوجينس_بلوجينس_وبينداتالودير_عند_سنابشوت_60_وبينداتالودير_يكستراكت_وبينداتالودير": "abx_plugins.plugins.opendataloader.on_Snapshot__60_opendataloader.extract_opendataloader",
    "ابكس_بلوجينس_بلوجينس_وبينداتالودير_عند_سنابشوت_60_وبينداتالودير_يكستراكت_وبينداتالودير_سيرياليزيد": "abx_plugins.plugins.opendataloader.on_Snapshot__60_opendataloader.extract_opendataloader_serialized",
    "ابكس_بلوجينس_جلب_بلوجينس_دير": "abx_plugins.get_plugins_dir",
}

ABX_PLUGINS_CONSTS = {
    "ابكس_بلوجينس_بلوجينس_أساس_وتيلس_بروسيس_EXIT_سكيبيد": "abx_plugins.plugins.base.utils.PROCESS_EXIT_SKIPPED",
    "ابكس_بلوجينس_بلوجينس_بارس_تكست_ورلس_عند_سنابشوت_71_بارس_تكست_ورلس_READ_CHUNK_SIZE": "abx_plugins.plugins.parse_txt_urls.on_Snapshot__71_parse_txt_urls.READ_CHUNK_SIZE",
    "ابكس_بلوجينس_بلوجينس_بارس_تكست_ورلس_عند_سنابشوت_71_بارس_تكست_ورلس_URLS_فيلينام": "abx_plugins.plugins.parse_txt_urls.on_Snapshot__71_parse_txt_urls.URLS_FILENAME",
    "ابكس_بلوجينس_بلوجينس_بارس_تكست_ورلس_عند_سنابشوت_71_بارس_تكست_ورلس_URL_SCAN_وفيرلاب": "abx_plugins.plugins.parse_txt_urls.on_Snapshot__71_parse_txt_urls.URL_SCAN_OVERLAP",
    "ابكس_بلوجينس_بلوجينس_بارس_تكست_ورلس_عند_سنابشوت_71_بارس_تكست_ورلس_بلوجين_DIR": "abx_plugins.plugins.parse_txt_urls.on_Snapshot__71_parse_txt_urls.PLUGIN_DIR",
    "ابكس_بلوجينس_بلوجينس_بارس_تكست_ورلس_عند_سنابشوت_71_بارس_تكست_ورلس_بلوجين_NAME": "abx_plugins.plugins.parse_txt_urls.on_Snapshot__71_parse_txt_urls.PLUGIN_NAME",
    "ابكس_بلوجينس_بلوجينس_بارس_تكست_ورلس_عند_سنابشوت_71_بارس_تكست_ورلس_نوريسولتس_اوتبوت": "abx_plugins.plugins.parse_txt_urls.on_Snapshot__71_parse_txt_urls.NORESULTS_OUTPUT",
    "ابكس_بلوجينس_بلوجينس_ترافيلاتورا_عند_سنابشوت_59_ترافيلاتورا_بلوجين_DIR": "abx_plugins.plugins.trafilatura.on_Snapshot__59_trafilatura.PLUGIN_DIR",
    "ابكس_بلوجينس_بلوجينس_ديفودل_عند_سنابشوت_57_ديفودل_HTML_FILE": "abx_plugins.plugins.defuddle.on_Snapshot__57_defuddle.HTML_FILE",
    "ابكس_بلوجينس_بلوجينس_ديفودل_عند_سنابشوت_57_ديفودل_TEXT_FILE": "abx_plugins.plugins.defuddle.on_Snapshot__57_defuddle.TEXT_FILE",
    "ابكس_بلوجينس_بلوجينس_ديفودل_عند_سنابشوت_57_ديفودل_بلوجين_DIR": "abx_plugins.plugins.defuddle.on_Snapshot__57_defuddle.PLUGIN_DIR",
    "ابكس_بلوجينس_بلوجينس_ديفودل_عند_سنابشوت_57_ديفودل_ميتاداتا_FILE": "abx_plugins.plugins.defuddle.on_Snapshot__57_defuddle.METADATA_FILE",
    "ابكس_بلوجينس_بلوجينس_ريدابيليتي_عند_سنابشوت_56_ريدابيليتي_BIN_NAME": "abx_plugins.plugins.readability.on_Snapshot__56_readability.BIN_NAME",
    "ابكس_بلوجينس_بلوجينس_ريدابيليتي_عند_سنابشوت_56_ريدابيليتي_BIN_بروفيديرس": "abx_plugins.plugins.readability.on_Snapshot__56_readability.BIN_PROVIDERS",
    "ابكس_بلوجينس_بلوجينس_ريدابيليتي_عند_سنابشوت_56_ريدابيليتي_TEXT_FILE": "abx_plugins.plugins.readability.on_Snapshot__56_readability.TEXT_FILE",
    "ابكس_بلوجينس_بلوجينس_ريدابيليتي_عند_سنابشوت_56_ريدابيليتي_اوتبوت_FILE": "abx_plugins.plugins.readability.on_Snapshot__56_readability.OUTPUT_FILE",
    "ابكس_بلوجينس_بلوجينس_ريدابيليتي_عند_سنابشوت_56_ريدابيليتي_بلوجين_DIR": "abx_plugins.plugins.readability.on_Snapshot__56_readability.PLUGIN_DIR",
    "ابكس_بلوجينس_بلوجينس_ريدابيليتي_عند_سنابشوت_56_ريدابيليتي_بلوجين_NAME": "abx_plugins.plugins.readability.on_Snapshot__56_readability.PLUGIN_NAME",
    "ابكس_بلوجينس_بلوجينس_ريدابيليتي_عند_سنابشوت_56_ريدابيليتي_ميتاداتا_FILE": "abx_plugins.plugins.readability.on_Snapshot__56_readability.METADATA_FILE",
    "ابكس_بلوجينس_بلوجينس_سيرتش_باكيند_سونيك_دايمون_SONIC_دايمون_EVENT_TYPE": "abx_plugins.plugins.search_backend_sonic.daemon.SONIC_DAEMON_EVENT_TYPE",
    "ابكس_بلوجينس_بلوجينس_سيرتش_باكيند_سونيك_دايمون_SONIC_وركير_NAME": "abx_plugins.plugins.search_backend_sonic.daemon.SONIC_WORKER_NAME",
    "ابكس_بلوجينس_بلوجينس_سينجليفيل_عند_سنابشوت_50_سينجليفيل_BIN_NAME": "abx_plugins.plugins.singlefile.on_Snapshot__50_singlefile.BIN_NAME",
    "ابكس_بلوجينس_بلوجينس_سينجليفيل_عند_سنابشوت_50_سينجليفيل_BIN_بروفيديرس": "abx_plugins.plugins.singlefile.on_Snapshot__50_singlefile.BIN_PROVIDERS",
    "ابكس_بلوجينس_بلوجينس_سينجليفيل_عند_سنابشوت_50_سينجليفيل_اوتبوت_FILE": "abx_plugins.plugins.singlefile.on_Snapshot__50_singlefile.OUTPUT_FILE",
    "ابكس_بلوجينس_بلوجينس_سينجليفيل_عند_سنابشوت_50_سينجليفيل_بلوجين_DIR": "abx_plugins.plugins.singlefile.on_Snapshot__50_singlefile.PLUGIN_DIR",
    "ابكس_بلوجينس_بلوجينس_سينجليفيل_عند_سنابشوت_50_سينجليفيل_بلوجين_NAME": "abx_plugins.plugins.singlefile.on_Snapshot__50_singlefile.PLUGIN_NAME",
    "ابكس_بلوجينس_بلوجينس_سينجليفيل_عند_سنابشوت_50_سينجليفيل_تشروم_سيسيون_DIR": "abx_plugins.plugins.singlefile.on_Snapshot__50_singlefile.CHROME_SESSION_DIR",
    "ابكس_بلوجينس_بلوجينس_ميركوري_عند_سنابشوت_57_ميركوري_BIN_NAME": "abx_plugins.plugins.mercury.on_Snapshot__57_mercury.BIN_NAME",
    "ابكس_بلوجينس_بلوجينس_ميركوري_عند_سنابشوت_57_ميركوري_BIN_بروفيديرس": "abx_plugins.plugins.mercury.on_Snapshot__57_mercury.BIN_PROVIDERS",
    "ابكس_بلوجينس_بلوجينس_ميركوري_عند_سنابشوت_57_ميركوري_HTML_FILE": "abx_plugins.plugins.mercury.on_Snapshot__57_mercury.HTML_FILE",
    "ابكس_بلوجينس_بلوجينس_ميركوري_عند_سنابشوت_57_ميركوري_TEXT_FILE": "abx_plugins.plugins.mercury.on_Snapshot__57_mercury.TEXT_FILE",
    "ابكس_بلوجينس_بلوجينس_ميركوري_عند_سنابشوت_57_ميركوري_بلوجين_DIR": "abx_plugins.plugins.mercury.on_Snapshot__57_mercury.PLUGIN_DIR",
    "ابكس_بلوجينس_بلوجينس_ميركوري_عند_سنابشوت_57_ميركوري_بلوجين_NAME": "abx_plugins.plugins.mercury.on_Snapshot__57_mercury.PLUGIN_NAME",
    "ابكس_بلوجينس_بلوجينس_ميركوري_عند_سنابشوت_57_ميركوري_ميتاداتا_FILE": "abx_plugins.plugins.mercury.on_Snapshot__57_mercury.METADATA_FILE",
    "ابكس_بلوجينس_بلوجينس_هاشيس_عند_سنابشوت_93_هاشيس_بلوجين_DIR": "abx_plugins.plugins.hashes.on_Snapshot__93_hashes.PLUGIN_DIR",
    "ابكس_بلوجينس_بلوجينس_وبينداتالودير_عند_سنابشوت_60_وبينداتالودير_BIN_NAME": "abx_plugins.plugins.opendataloader.on_Snapshot__60_opendataloader.BIN_NAME",
    "ابكس_بلوجينس_بلوجينس_وبينداتالودير_عند_سنابشوت_60_وبينداتالودير_BIN_بروفيديرس": "abx_plugins.plugins.opendataloader.on_Snapshot__60_opendataloader.BIN_PROVIDERS",
    "ابكس_بلوجينس_بلوجينس_وبينداتالودير_عند_سنابشوت_60_وبينداتالودير_TEXT_FILE": "abx_plugins.plugins.opendataloader.on_Snapshot__60_opendataloader.TEXT_FILE",
    "ابكس_بلوجينس_بلوجينس_وبينداتالودير_عند_سنابشوت_60_وبينداتالودير_اوتبوت_FILE": "abx_plugins.plugins.opendataloader.on_Snapshot__60_opendataloader.OUTPUT_FILE",
    "ابكس_بلوجينس_بلوجينس_وبينداتالودير_عند_سنابشوت_60_وبينداتالودير_بلوجين_DIR": "abx_plugins.plugins.opendataloader.on_Snapshot__60_opendataloader.PLUGIN_DIR",
    "ابكس_بلوجينس_بلوجينس_وبينداتالودير_عند_سنابشوت_60_وبينداتالودير_بلوجين_NAME": "abx_plugins.plugins.opendataloader.on_Snapshot__60_opendataloader.PLUGIN_NAME",
    "ابكس_بلوجينس_بلوجينس_وبينداتالودير_عند_سنابشوت_60_وبينداتالودير_ميتاداتا_FILE": "abx_plugins.plugins.opendataloader.on_Snapshot__60_opendataloader.METADATA_FILE",
}

IMPORT_MODULES = ['abx_plugins', 'abx_plugins.plugins.archivewebpage.replay_preview', 'abx_plugins.plugins.base.test_utils', 'abx_plugins.plugins.base.url_cleaning', 'abx_plugins.plugins.base.utils', 'abx_plugins.plugins.claudecode.claudecode_utils', 'abx_plugins.plugins.defuddle.on_Snapshot__57_defuddle', 'abx_plugins.plugins.hashes.on_Snapshot__93_hashes', 'abx_plugins.plugins.mercury.on_Snapshot__57_mercury', 'abx_plugins.plugins.opendataloader.on_Snapshot__60_opendataloader', 'abx_plugins.plugins.parse_txt_urls.on_Snapshot__71_parse_txt_urls', 'abx_plugins.plugins.readability.on_Snapshot__56_readability', 'abx_plugins.plugins.search_backend_ripgrep.search', 'abx_plugins.plugins.search_backend_sonic.daemon', 'abx_plugins.plugins.search_backend_sonic.search', 'abx_plugins.plugins.search_backend_sqlite.search', 'abx_plugins.plugins.singlefile.on_Snapshot__50_singlefile', 'abx_plugins.plugins.trafilatura.on_Snapshot__59_trafilatura']
IMPORT_CHECK = r"(?<![\w.])(?:abx_plugins)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ABX_PLUGINS_HELP = [
    "# abx_plugins - مكتبة abx_plugins للغة APL",
]

_ABX_PLUGINS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _abx_plugins_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ABX_PLUGINS_CONSTS:
        return ABX_PLUGINS_CONSTS[word]
    if word in ABX_PLUGINS_FUNCS:
        return ABX_PLUGINS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ABX_PLUGINS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ABX_PLUGINS_TOKEN.sub(_abx_plugins_replace, text)

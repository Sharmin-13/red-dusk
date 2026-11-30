# Telegram handler inventory

Generated from `main.py` with `python -m scripts.route_inventory`. The trigger column shows the actual aiogram filter expression; dynamic callback values are covered by their prefix handler. The [feature guide](FEATURES.md) explains player and admin behavior in plain language.

Total registered message and callback routes: **169**.

| Update | Trigger | Handler | Source line |
| --- | --- | --- | ---: |
| message | `Command('cancel')` | `ccancel` | 396 |
| callback_query | `F.data == 'cancel_op'` | `ccancel2` | 399 |
| message | `Command('start')` | `start` | 403 |
| message | `Reg.code` | `reg` | 443 |
| message | `Command('language')` | `language_command` | 465 |
| callback_query | `F.data.in_({'lang_fa', 'lang_en'})` | `language_callback` | 470 |
| callback_query | `F.data == 'pm_menu'` | `pm_menu` | 479 |
| callback_query | `F.data == 'am_menu'` | `am_menu` | 482 |
| callback_query | `F.data == 'pm_sheet'` | `pm_sheet` | 485 |
| callback_query | `F.data == 'pm_barr'` | `pm_barr` | 491 |
| callback_query | `F.data == 'pm_build'` | `pm_build` | 496 |
| callback_query | `F.data == 'pm_war'` | `pm_war` | 502 |
| callback_query | `F.data == 'pm_diplo'` | `pm_diplo` | 508 |
| callback_query | `F.data == 'pm_help'` | `pm_help` | 515 |
| callback_query | `F.data == 'am_game'` | `am_game` | 524 |
| callback_query | `F.data == 'am_countries'` | `am_countries` | 529 |
| callback_query | `F.data == 'am_events'` | `am_events` | 532 |
| callback_query | `F.data == 'am_econ'` | `am_econ` | 535 |
| callback_query | `F.data == 'am_sec'` | `am_sec` | 538 |
| callback_query | `F.data == 'am_help'` | `am_help` | 541 |
| message | `F.text == 'پنل ادمین'` | `apanel_kb` | 552 |
| message | `Command('ping')` | `ping_cmd` | 559 |
| message | `Command('help')` | `helpm` | 568 |
| message | `F.text == '❓ راهنما'` | `helpm` | 568 |
| message | `Command('mediacheck')` | `mediacheck_cmd` | 581 |
| callback_query | `F.data.startswith('help_')` | `help_s` | 618 |
| message | `F.text == '📜 برگه کشور'` | `psheet` | 628 |
| message | `F.text == '🪖 پادگان'` | `pbarracks` | 636 |
| message | `F.text == '🏭 ساخت و ارتقا'` | `pbuild` | 642 |
| callback_query | `F.data == 'bm_b'` | `bm_b` | 646 |
| callback_query | `F.data.startswith('up_')` | `up_do` | 658 |
| callback_query | `F.data == 'bm_u'` | `bm_u` | 669 |
| callback_query | `F.data.startswith('bcat_')` | `bcat` | 676 |
| callback_query | `F.data.startswith('bd_')` | `bd_do` | 694 |
| callback_query | `F.data == 'wm_m'` | `wm_m` | 707 |
| callback_query | `F.data.startswith('ms_')` | `ms_t` | 713 |
| callback_query | `F.data.startswith('mu_')` | `mu_t` | 722 |
| message | `P.missile_point` | `mp_do` | 727 |
| message | `P.missile_count` | `mc_do` | 732 |
| callback_query | `F.data == 'wm_l'` | `wm_l` | 763 |
| callback_query | `F.data.startswith('mc_')` | `mc_t` | 770 |
| message | `P.march_src` | `march_src` | 779 |
| message | `P.march_dst` | `march_dst` | 783 |
| message | `P.march_hr` | `march_hr` | 787 |
| message | `P.march_forces` | `march_forces` | 792 |
| message | `F.text == '🤝 دیپلماسی'` | `pdiplo` | 836 |
| callback_query | `F.data == 'dm_l'` | `dm_l` | 842 |
| callback_query | `F.data == 'dm_w'` | `dm_w` | 846 |
| message | `P.tweet` | `tweet_do` | 852 |
| callback_query | `F.data == 'dm_r'` | `dm_r` | 871 |
| callback_query | `F.data.startswith('rl_')` | `rl_pick` | 875 |
| message | `P.add_role` | `role_do` | 879 |
| callback_query | `F.data == 'dm_t'` | `dm_t` | 891 |
| callback_query | `F.data.startswith('tr_')` | `tr_t` | 897 |
| callback_query | `F.data.startswith('tfg_')` | `tfg_t` | 901 |
| message | `P.tga` | `tga_do` | 905 |
| callback_query | `F.data.startswith('tgr_')` | `tgr_t` | 912 |
| message | `P.tga2` | `tga2_do` | 916 |
| callback_query | `F.data == 'dm_p'` | `dm_p` | 925 |
| callback_query | `F.data.startswith('tc_')` | `tc_do` | 936 |
| callback_query | `F.data.startswith('tx_')` | `tx_do` | 981 |
| callback_query | `F.data == 'dm_m'` | `dm_m` | 986 |
| callback_query | `F.data == 'sell_new'` | `sell_new` | 992 |
| callback_query | `F.data.startswith('sl_')` | `sl_t` | 999 |
| message | `P.lq` | `lq_do` | 1004 |
| callback_query | `F.data.startswith('buy_')` | `buy_do` | 1013 |
| message | `F.text == '🎮 مدیریت بازی'` | `agame` | 1018 |
| callback_query | `F.data == 'ag_c'` | `ag_c` | 1026 |
| callback_query | `F.data.startswith('gc_')` | `gc_do` | 1030 |
| callback_query | `F.data == 'ag_l'` | `ag_l` | 1037 |
| callback_query | `F.data == 'ag_y'` | `ag_y` | 1045 |
| callback_query | `F.data == 'agy_yes'` | `agy_yes` | 1050 |
| callback_query | `F.data == 'ag_f'` | `ag_f` | 1056 |
| callback_query | `F.data == 'agf_yes'` | `agf_yes` | 1060 |
| callback_query | `F.data == 'ag_t'` | `ag_t` | 1066 |
| callback_query | `F.data == 'op_set'` | `op_set` | 1071 |
| message | `A.opec_price` | `op_price` | 1076 |
| callback_query | `F.data == 'shop_menu'` | `shop_menu` | 1088 |
| callback_query | `F.data == 'sha_new'` | `shop_new` | 1106 |
| message | `A.shop_item` | `shop_save` | 1123 |
| callback_query | `F.data == 'shop_countries'` | `shop_countries` | 1159 |
| callback_query | `F.data.startswith('shopc_')` | `shop_country` | 1167 |
| callback_query | `F.data.startswith('sht_')` | `shop_toggle` | 1192 |
| message | `F.text == '📋 کشورها'` | `acountries` | 1221 |
| callback_query | `F.data.startswith('cs_')` | `cs_menu` | 1225 |
| callback_query | `F.data.startswith('py_')` | `py_t` | 1239 |
| callback_query | `F.data.startswith('sh_')` | `sh_do` | 1246 |
| callback_query | `F.data.startswith('ed_')` | `ed_t` | 1250 |
| callback_query | `F.data.startswith('edr_')` | `edr_t` | 1260 |
| message | `A.eval_` | `eval_do` | 1266 |
| callback_query | `F.data.startswith('fl_')` | `fl_t` | 1285 |
| callback_query | `F.data.startswith('fls_')` | `fls_do` | 1297 |
| callback_query | `F.data.startswith('flw_')` | `flw_do` | 1303 |
| callback_query | `F.data.startswith('pr_')` | `pr_t` | 1309 |
| message | `A.pr` | `pr_do` | 1314 |
| callback_query | `F.data.startswith('pe_')` | `pe_t` | 1322 |
| callback_query | `F.data.startswith('pec_')` | `pec_t` | 1331 |
| callback_query | `F.data.startswith('ppl_')` | `ppl_t` | 1337 |
| message | `A.pe` | `pe_do` | 1343 |
| callback_query | `F.data.startswith('uq_')` | `uq_t` | 1369 |
| callback_query | `F.data.startswith('uqc_')` | `uqc_t` | 1377 |
| callback_query | `F.data.startswith('uqu_')` | `uqu_t` | 1390 |
| message | `A.ue_state` | `ue_save` | 1399 |
| callback_query | `F.data.startswith('inf_')` | `inf_t` | 1417 |
| message | `A.inf` | `inf_do` | 1422 |
| callback_query | `F.data.startswith('blv_')` | `blv_t` | 1430 |
| callback_query | `F.data.startswith('blvb_')` | `blvb_t` | 1442 |
| callback_query | `F.data.startswith('blvp_')` | `blvp_do` | 1451 |
| callback_query | `F.data.startswith('blvm_')` | `blvm_do` | 1463 |
| callback_query | `F.data.startswith('blvw_')` | `blvw_t` | 1474 |
| message | `A.blv_state` | `blv_save` | 1480 |
| callback_query | `F.data.startswith('cap_')` | `cap_t` | 1494 |
| callback_query | `F.data.startswith('capb_')` | `capb_t` | 1500 |
| callback_query | `F.data.startswith('capv_')` | `capv_do` | 1508 |
| message | `A.cap` | `cap_do` | 1519 |
| callback_query | `F.data.startswith('sd_')` | `sd_t` | 1525 |
| callback_query | `F.data.startswith('sn_')` | `sn_do` | 1530 |
| callback_query | `F.data.startswith('ab_')` | `ab_t` | 1534 |
| message | `A.ab_name` | `ab_name` | 1539 |
| message | `A.ab_restype` | `ab_restype` | 1544 |
| message | `A.ab_per` | `ab_per` | 1550 |
| message | `A.ab_cost` | `ab_cost` | 1557 |
| message | `A.ab_max` | `ab_max` | 1564 |
| callback_query | `F.data.startswith('sc_')` | `sc_t` | 1573 |
| callback_query | `F.data.startswith('scc_')` | `scc_t` | 1580 |
| message | `A.sc` | `sc_do` | 1587 |
| callback_query | `F.data.startswith('crl_')` | `crl_list` | 1607 |
| callback_query | `F.data.startswith('rld_')` | `rl_del` | 1616 |
| callback_query | `F.data.startswith('pp_')` | `pp_view` | 1620 |
| callback_query | `F.data.startswith('ps_')` | `ps_edit` | 1628 |
| message | `A.parl_state` | `ps_save` | 1633 |
| callback_query | `F.data.startswith('rs_')` | `rs_t` | 1644 |
| message | `A.reset_confirm` | `rs_do` | 1649 |
| callback_query | `F.data.startswith('kk_')` | `kk_t` | 1656 |
| message | `A.kick_confirm` | `kk_do` | 1661 |
| message | `F.text == '⚔️ رویدادها و رسانه'` | `aevents` | 1669 |
| callback_query | `F.data == 'ev_m'` | `ev_m` | 1674 |
| callback_query | `F.data == 'md_md_custom'` | `md_ck` | 1678 |
| message | `A.mkey` | `mkey_do` | 1682 |
| callback_query | `F.data.startswith('md_')` | `md_t` | 1686 |
| message | `A.media` | `media_do` | 1691 |
| callback_query | `F.data == 'ev_b'` | `ev_b` | 1700 |
| callback_query | `F.data.startswith('bl_')` | `bl_do` | 1704 |
| callback_query | `F.data == 'ev_a'` | `ev_a` | 1710 |
| message | `F.text == '📊 اقتصاد و امتیاز'` | `aecon` | 1720 |
| callback_query | `F.data == 'ec_s'` | `ec_s` | 1726 |
| callback_query | `F.data == 'ec_b'` | `ec_b` | 1730 |
| callback_query | `F.data == 'ec_t'` | `ec_t` | 1742 |
| callback_query | `F.data == 'ec_l'` | `ec_l` | 1747 |
| callback_query | `F.data.startswith('lg_')` | `lg_do` | 1752 |
| callback_query | `F.data.startswith('dl_')` | `dl_do` | 1762 |
| callback_query | `F.data == 'ec_q'` | `ec_q` | 1766 |
| message | `A.slog` | `slog_do` | 1770 |
| message | `F.text == '🔐 امنیت و ریست'` | `asecurity` | 1778 |
| callback_query | `F.data == 'sec_rs'` | `sec_rs` | 1783 |
| callback_query | `F.data == 'sec_kk'` | `sec_kk` | 1787 |
| callback_query | `F.data == 'sec_wa'` | `sec_wa` | 1791 |
| message | `A.wipe_confirm` | `wa_do` | 1795 |
| callback_query | `F.data == 'undo_menu'` | `undo_menu` | 1803 |
| callback_query | `F.data.startswith('undox_')` | `undox_do` | 1809 |
| callback_query | `F.data.startswith('undo_')` | `undo_do` | 1852 |
| callback_query | `F.data == 'bk_build'` | `bk_build` | 1868 |
| callback_query | `F.data == 'bk_war'` | `bk_war` | 1871 |
| callback_query | `F.data == 'bk_diplo'` | `bk_diplo` | 1874 |
| callback_query | `F.data == 'bk_econ'` | `bk_econ` | 1877 |
| callback_query | `F.data == 'bk_events'` | `bk_events` | 1880 |
| callback_query | `F.data.startswith('mdf_')` | `mdf_t` | 1884 |
| callback_query | `F.data.startswith('mdft_')` | `mdft_t` | 1900 |
| message | `A.modif_pct` | `mdf_save` | 1908 |

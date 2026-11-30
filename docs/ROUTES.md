# Telegram handler inventory

Generated from `main.py` with `python -m scripts.route_inventory`. The trigger column shows the actual aiogram filter expression; dynamic callback values are covered by their prefix handler. The [feature guide](FEATURES.md) explains player and admin behavior in plain language.

Total registered message and callback routes: **169**.

| Update | Trigger | Handler | Source line |
| --- | --- | --- | ---: |
| message | `Command('cancel')` | `ccancel` | 398 |
| callback_query | `F.data == 'cancel_op'` | `ccancel2` | 401 |
| message | `Command('start')` | `start` | 405 |
| message | `Reg.code` | `reg` | 445 |
| message | `Command('language')` | `language_command` | 471 |
| callback_query | `F.data.in_({'lang_fa', 'lang_en'})` | `language_callback` | 476 |
| callback_query | `F.data == 'pm_menu'` | `pm_menu` | 485 |
| callback_query | `F.data == 'am_menu'` | `am_menu` | 488 |
| callback_query | `F.data == 'pm_sheet'` | `pm_sheet` | 491 |
| callback_query | `F.data == 'pm_barr'` | `pm_barr` | 497 |
| callback_query | `F.data == 'pm_build'` | `pm_build` | 502 |
| callback_query | `F.data == 'pm_war'` | `pm_war` | 508 |
| callback_query | `F.data == 'pm_diplo'` | `pm_diplo` | 514 |
| callback_query | `F.data == 'pm_help'` | `pm_help` | 521 |
| callback_query | `F.data == 'am_game'` | `am_game` | 530 |
| callback_query | `F.data == 'am_countries'` | `am_countries` | 537 |
| callback_query | `F.data == 'am_events'` | `am_events` | 542 |
| callback_query | `F.data == 'am_econ'` | `am_econ` | 548 |
| callback_query | `F.data == 'am_sec'` | `am_sec` | 554 |
| callback_query | `F.data == 'am_help'` | `am_help` | 560 |
| message | `F.text == 'پنل ادمین'` | `apanel_kb` | 571 |
| message | `Command('ping')` | `ping_cmd` | 578 |
| message | `Command('help')` | `helpm` | 587 |
| message | `F.text == '❓ راهنما'` | `helpm` | 587 |
| message | `Command('mediacheck')` | `mediacheck_cmd` | 600 |
| callback_query | `F.data.startswith('help_')` | `help_s` | 637 |
| message | `F.text == '📜 برگه کشور'` | `psheet` | 647 |
| message | `F.text == '🪖 پادگان'` | `pbarracks` | 655 |
| message | `F.text == '🏭 ساخت و ارتقا'` | `pbuild` | 661 |
| callback_query | `F.data == 'bm_b'` | `bm_b` | 665 |
| callback_query | `F.data.startswith('up_')` | `up_do` | 687 |
| callback_query | `F.data == 'bm_u'` | `bm_u` | 698 |
| callback_query | `F.data.startswith('bcat_')` | `bcat` | 705 |
| callback_query | `F.data.startswith('bd_')` | `bd_do` | 724 |
| callback_query | `F.data == 'wm_m'` | `wm_m` | 738 |
| callback_query | `F.data.startswith('ms_')` | `ms_t` | 745 |
| callback_query | `F.data.startswith('mu_')` | `mu_t` | 758 |
| message | `P.missile_point` | `mp_do` | 763 |
| message | `P.missile_count` | `mc_do` | 771 |
| callback_query | `F.data == 'wm_l'` | `wm_l` | 803 |
| callback_query | `F.data.startswith('mc_')` | `mc_t` | 811 |
| message | `P.march_src` | `march_src` | 823 |
| message | `P.march_dst` | `march_dst` | 830 |
| message | `P.march_hr` | `march_hr` | 837 |
| message | `P.march_forces` | `march_forces` | 845 |
| message | `F.text == '🤝 دیپلماسی'` | `pdiplo` | 889 |
| callback_query | `F.data == 'dm_l'` | `dm_l` | 895 |
| callback_query | `F.data == 'dm_w'` | `dm_w` | 899 |
| message | `P.tweet` | `tweet_do` | 905 |
| callback_query | `F.data == 'dm_r'` | `dm_r` | 929 |
| callback_query | `F.data.startswith('rl_')` | `rl_pick` | 934 |
| message | `P.add_role` | `role_do` | 938 |
| callback_query | `F.data == 'dm_t'` | `dm_t` | 952 |
| callback_query | `F.data.startswith('tr_')` | `tr_t` | 959 |
| callback_query | `F.data.startswith('tfg_')` | `tfg_t` | 965 |
| message | `P.tga` | `tga_do` | 969 |
| callback_query | `F.data.startswith('tgr_')` | `tgr_t` | 978 |
| message | `P.tga2` | `tga2_do` | 982 |
| callback_query | `F.data == 'dm_p'` | `dm_p` | 991 |
| callback_query | `F.data.startswith('tc_')` | `tc_do` | 1007 |
| callback_query | `F.data.startswith('tx_')` | `tx_do` | 1042 |
| callback_query | `F.data == 'dm_m'` | `dm_m` | 1047 |
| callback_query | `F.data == 'sell_new'` | `sell_new` | 1054 |
| callback_query | `F.data.startswith('sl_')` | `sl_t` | 1066 |
| message | `P.lq` | `lq_do` | 1071 |
| callback_query | `F.data.startswith('buy_')` | `buy_do` | 1080 |
| message | `F.text == '🎮 مدیریت بازی'` | `agame` | 1086 |
| callback_query | `F.data == 'ag_c'` | `ag_c` | 1094 |
| callback_query | `F.data.startswith('gc_')` | `gc_do` | 1099 |
| callback_query | `F.data == 'ag_l'` | `ag_l` | 1108 |
| callback_query | `F.data == 'ag_y'` | `ag_y` | 1117 |
| callback_query | `F.data == 'agy_yes'` | `agy_yes` | 1124 |
| callback_query | `F.data == 'ag_f'` | `ag_f` | 1132 |
| callback_query | `F.data == 'agf_yes'` | `agf_yes` | 1138 |
| callback_query | `F.data == 'ag_t'` | `ag_t` | 1144 |
| callback_query | `F.data == 'op_set'` | `op_set` | 1150 |
| message | `A.opec_price` | `op_price` | 1155 |
| callback_query | `F.data == 'shop_menu'` | `shop_menu` | 1167 |
| callback_query | `F.data == 'sha_new'` | `shop_new` | 1185 |
| message | `A.shop_item` | `shop_save` | 1202 |
| callback_query | `F.data == 'shop_countries'` | `shop_countries` | 1238 |
| callback_query | `F.data.startswith('shopc_')` | `shop_country` | 1246 |
| callback_query | `F.data.startswith('sht_')` | `shop_toggle` | 1271 |
| message | `F.text == '📋 کشورها'` | `acountries` | 1300 |
| callback_query | `F.data.startswith('cs_')` | `cs_menu` | 1304 |
| callback_query | `F.data.startswith('py_')` | `py_t` | 1322 |
| callback_query | `F.data.startswith('sh_')` | `sh_do` | 1329 |
| callback_query | `F.data.startswith('ed_')` | `ed_t` | 1333 |
| callback_query | `F.data.startswith('edr_')` | `edr_t` | 1345 |
| message | `A.eval_` | `eval_do` | 1352 |
| callback_query | `F.data.startswith('fl_')` | `fl_t` | 1372 |
| callback_query | `F.data.startswith('fls_')` | `fls_do` | 1392 |
| callback_query | `F.data.startswith('flw_')` | `flw_do` | 1400 |
| callback_query | `F.data.startswith('pr_')` | `pr_t` | 1408 |
| message | `A.pr` | `pr_do` | 1413 |
| callback_query | `F.data.startswith('pe_')` | `pe_t` | 1426 |
| callback_query | `F.data.startswith('pec_')` | `pec_t` | 1435 |
| callback_query | `F.data.startswith('ppl_')` | `ppl_t` | 1441 |
| message | `A.pe` | `pe_do` | 1447 |
| callback_query | `F.data.startswith('uq_')` | `uq_t` | 1473 |
| callback_query | `F.data.startswith('uqc_')` | `uqc_t` | 1481 |
| callback_query | `F.data.startswith('uqu_')` | `uqu_t` | 1494 |
| message | `A.ue_state` | `ue_save` | 1503 |
| callback_query | `F.data.startswith('inf_')` | `inf_t` | 1521 |
| message | `A.inf` | `inf_do` | 1526 |
| callback_query | `F.data.startswith('blv_')` | `blv_t` | 1534 |
| callback_query | `F.data.startswith('blvb_')` | `blvb_t` | 1546 |
| callback_query | `F.data.startswith('blvp_')` | `blvp_do` | 1555 |
| callback_query | `F.data.startswith('blvm_')` | `blvm_do` | 1567 |
| callback_query | `F.data.startswith('blvw_')` | `blvw_t` | 1578 |
| message | `A.blv_state` | `blv_save` | 1584 |
| callback_query | `F.data.startswith('cap_')` | `cap_t` | 1598 |
| callback_query | `F.data.startswith('capb_')` | `capb_t` | 1604 |
| callback_query | `F.data.startswith('capv_')` | `capv_do` | 1612 |
| message | `A.cap` | `cap_do` | 1623 |
| callback_query | `F.data.startswith('sd_')` | `sd_t` | 1629 |
| callback_query | `F.data.startswith('sn_')` | `sn_do` | 1634 |
| callback_query | `F.data.startswith('ab_')` | `ab_t` | 1638 |
| message | `A.ab_name` | `ab_name` | 1643 |
| message | `A.ab_restype` | `ab_restype` | 1648 |
| message | `A.ab_per` | `ab_per` | 1654 |
| message | `A.ab_cost` | `ab_cost` | 1661 |
| message | `A.ab_max` | `ab_max` | 1668 |
| callback_query | `F.data.startswith('sc_')` | `sc_t` | 1677 |
| callback_query | `F.data.startswith('scc_')` | `scc_t` | 1684 |
| message | `A.sc` | `sc_do` | 1691 |
| callback_query | `F.data.startswith('crl_')` | `crl_list` | 1711 |
| callback_query | `F.data.startswith('rld_')` | `rl_del` | 1720 |
| callback_query | `F.data.startswith('pp_')` | `pp_view` | 1724 |
| callback_query | `F.data.startswith('ps_')` | `ps_edit` | 1732 |
| message | `A.parl_state` | `ps_save` | 1737 |
| callback_query | `F.data.startswith('rs_')` | `rs_t` | 1748 |
| message | `A.reset_confirm` | `rs_do` | 1753 |
| callback_query | `F.data.startswith('kk_')` | `kk_t` | 1760 |
| message | `A.kick_confirm` | `kk_do` | 1765 |
| message | `F.text == '⚔️ رویدادها و رسانه'` | `aevents` | 1773 |
| callback_query | `F.data == 'ev_m'` | `ev_m` | 1778 |
| callback_query | `F.data == 'md_md_custom'` | `md_ck` | 1782 |
| message | `A.mkey` | `mkey_do` | 1786 |
| callback_query | `F.data.startswith('md_')` | `md_t` | 1790 |
| message | `A.media` | `media_do` | 1795 |
| callback_query | `F.data == 'ev_b'` | `ev_b` | 1804 |
| callback_query | `F.data.startswith('bl_')` | `bl_do` | 1808 |
| callback_query | `F.data == 'ev_a'` | `ev_a` | 1814 |
| message | `F.text == '📊 اقتصاد و امتیاز'` | `aecon` | 1824 |
| callback_query | `F.data == 'ec_s'` | `ec_s` | 1830 |
| callback_query | `F.data == 'ec_b'` | `ec_b` | 1834 |
| callback_query | `F.data == 'ec_t'` | `ec_t` | 1846 |
| callback_query | `F.data == 'ec_l'` | `ec_l` | 1851 |
| callback_query | `F.data.startswith('lg_')` | `lg_do` | 1856 |
| callback_query | `F.data.startswith('dl_')` | `dl_do` | 1866 |
| callback_query | `F.data == 'ec_q'` | `ec_q` | 1870 |
| message | `A.slog` | `slog_do` | 1874 |
| message | `F.text == '🔐 امنیت و ریست'` | `asecurity` | 1882 |
| callback_query | `F.data == 'sec_rs'` | `sec_rs` | 1887 |
| callback_query | `F.data == 'sec_kk'` | `sec_kk` | 1891 |
| callback_query | `F.data == 'sec_wa'` | `sec_wa` | 1895 |
| message | `A.wipe_confirm` | `wa_do` | 1899 |
| callback_query | `F.data == 'undo_menu'` | `undo_menu` | 1907 |
| callback_query | `F.data.startswith('undox_')` | `undox_do` | 1913 |
| callback_query | `F.data.startswith('undo_')` | `undo_do` | 1956 |
| callback_query | `F.data == 'bk_build'` | `bk_build` | 1972 |
| callback_query | `F.data == 'bk_war'` | `bk_war` | 1975 |
| callback_query | `F.data == 'bk_diplo'` | `bk_diplo` | 1978 |
| callback_query | `F.data == 'bk_econ'` | `bk_econ` | 1981 |
| callback_query | `F.data == 'bk_events'` | `bk_events` | 1984 |
| callback_query | `F.data.startswith('mdf_')` | `mdf_t` | 1988 |
| callback_query | `F.data.startswith('mdft_')` | `mdft_t` | 2004 |
| message | `A.modif_pct` | `mdf_save` | 2012 |

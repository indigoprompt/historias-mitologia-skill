#!/usr/bin/env node
// Paquete solo B8 (mitología griega): todas las órdenes van al flujo B8, igual que hacía
// el autopilot.mjs original con --style B8 (doctor, init, proposal, keyposes, prompts,
// validate, approve, preview, render, deliver, demo).
import {runB8} from './b8-workflow.mjs';
const [command, ...args] = process.argv.slice(2);
try { process.exitCode = runB8(command || 'help', args); }
catch (e) { console.error(e.message); process.exitCode = 1; }

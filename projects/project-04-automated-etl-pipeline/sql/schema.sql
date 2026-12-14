--
-- PostgreSQL database dump
--

\restrict X3La17TlNauH1eVNYSLcS7b1WYoiaPgxkLqDLzGIctWP38JtiUC0khyUldNGrS5

-- Dumped from database version 18.4
-- Dumped by pg_dump version 18.4

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: rejected_work_orders; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.rejected_work_orders (
    rejectionid bigint NOT NULL,
    workorderid text,
    dateopened text,
    branch text,
    customer text,
    technician text,
    equipmenttype text,
    priority text,
    status text,
    hoursworked text,
    completiondate text,
    rejectionreason text NOT NULL
);


--
-- Name: rejected_work_orders_rejectionid_seq; Type: SEQUENCE; Schema: public; Owner: -
--

ALTER TABLE public.rejected_work_orders ALTER COLUMN rejectionid ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.rejected_work_orders_rejectionid_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: valid_work_orders; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.valid_work_orders (
    workorderid text NOT NULL,
    dateopened date NOT NULL,
    branch text,
    customer text,
    technician text,
    equipmenttype text,
    priority text,
    status text,
    hoursworked numeric(10,2),
    completiondate date
);


--
-- Name: rejected_work_orders rejected_work_orders_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.rejected_work_orders
    ADD CONSTRAINT rejected_work_orders_pkey PRIMARY KEY (rejectionid);


--
-- Name: valid_work_orders valid_work_orders_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.valid_work_orders
    ADD CONSTRAINT valid_work_orders_pkey PRIMARY KEY (workorderid);


--
-- PostgreSQL database dump complete
--

\unrestrict X3La17TlNauH1eVNYSLcS7b1WYoiaPgxkLqDLzGIctWP38JtiUC0khyUldNGrS5

